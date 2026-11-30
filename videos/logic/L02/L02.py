# -*- coding: utf-8 -*-
"""L02 · טבלאות אמת, טאוטולוגיה וסתירה — video script (build: tools/video/vid.py L02).

Source: courses/logic/C02.js (lesson + goal). Exam anchor: original בסגנון מבחן ("define tautology; is
((p→q)∧(q→r))→(p→r) a tautology?"), bank={}. The real tautology item 26A-A-Q1a is a C02 quiz item and the
contradiction item 19A-A-Q1a too; no other exam asks this, so no bank id is solved here.
Not used on purpose: the row count for FOUR variables (C02-Q1: only 3 variables = 2·2·2 rows is said, no general
formula), (p∨q)→r and its 5 true rows (C02-Q2), the C02-Q3 options ((p∧q)→p, p→(p∧q), (p∨q)→p, p∧¬p),
(p→q)∧(p∧¬q) (C02-Q4), the lesson's (p→q)∧p, and 26A-A-Q1a's (p∨q)∧(¬p∨r)→(q∨r).
Worked examples (new): S=(p→r)∧(q∨¬r) built column by column (neither); (p∨q)∧(¬p∧¬q) (a contradiction);
(p∨q)→(p∧q) refuted by one row. Every column below is computed by brute force over all assignments.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_logic as w

imp = lambda a, b: (not a) or b
N3 = ["p", "q", "r"]
R3 = w.rows(N3)
idx = lambda **kv: next(i for i, e in enumerate(R3) if all(e[k] == v for k, v in kv.items()))

# ---------------------------------------------------------------- numbers (verified)
assert len(R3) == 2 * 2 * 2 == 8
assert [e["p"] for e in R3] == [True] * 4 + [False] * 4 and [e["r"] for e in R3] == [True, False] * 4

# example 1: S = (p→r) ∧ (q ∨ ¬r)
C1 = [("p\\to r", lambda e: imp(e["p"], e["r"])), ("\\neg r", lambda e: not e["r"]),
      ("q\\vee\\neg r", lambda e: e["q"] or not e["r"]),
      ("S", lambda e: imp(e["p"], e["r"]) and (e["q"] or not e["r"]))]
S1 = w.values(N3, C1[3][1])
assert S1 == [True, False, False, False, True, True, False, True]
T1 = [i for i, v in enumerate(S1) if v]
assert T1 == [0, 4, 5, 7] and len(T1) == 4                    # true in 4 rows, false in 4: neither
F_pr = [i for i in range(8) if not w.values(N3, C1[0][1])[i]]
assert F_pr == [1, 3]                                         # p→r fails exactly when p=T, r=F

# example 2: (p∨q) ∧ (¬p∧¬q) is a contradiction
N2 = ["p", "q"]
C2 = [("p\\vee q", lambda e: e["p"] or e["q"]), ("\\neg p\\wedge\\neg q", lambda e: not e["p"] and not e["q"]),
      ("K", lambda e: (e["p"] or e["q"]) and (not e["p"] and not e["q"]))]
assert w.values(N2, C2[2][1]) == [False] * 4
assert w.values(N2, C2[0][1]) == [True, True, True, False] and w.values(N2, C2[1][1]) == [False, False, False, True]
assert all(e["p"] or not e["p"] for e in w.rows(["p"]))                   # p∨¬p: a tautology

# example 3: (p∨q)→(p∧q) is not a tautology: one row (p=T, q=F) refutes it
conv = lambda e: imp(e["p"] or e["q"], e["p"] and e["q"])
bad = [i for i, e in enumerate(w.rows(N2)) if not conv(e)]
assert bad == [1, 2] and w.rows(N2)[1] == {"p": True, "q": False}

# exam (original): ((p→q)∧(q→r))→(p→r) is a tautology
A = lambda e: imp(e["p"], e["q"]) and imp(e["q"], e["r"])
SY = lambda e: imp(A(e), imp(e["p"], e["r"]))
assert all(SY(e) for e in R3)
fail_concl = [i for i, e in enumerate(R3) if not imp(e["p"], e["r"])]
assert fail_concl == [idx(p=True, q=True, r=False), idx(p=True, q=False, r=False)] == [1, 3]
assert all(not A(R3[i]) for i in fail_concl)                  # in both rows the premise is false
assert not imp(R3[1]["q"], R3[1]["r"]) and not imp(R3[3]["p"], R3[3]["q"])   # q→r fails in row 1, p→q in row 3

# ---------------------------------------------------------------- figures
TT1 = w.tt("a", N3, C1, widths=[70, 70, 70, 130, 110, 160, 90])
TT2 = w.tt("b", N2, C2, widths=[80, 80, 150, 200, 90])
TT0 = w.tt("o", N3, [], widths=[90, 90, 90])
CE = [("p\\to q", lambda e: imp(e["p"], e["q"])), ("q\\to r", lambda e: imp(e["q"], e["r"])),
      ("A", A), ("p\\to r", lambda e: imp(e["p"], e["r"])), ("A\\to(p\\to r)", SY)]
TTE = w.tt("e", N3, CE, widths=[62, 62, 62, 112, 112, 70, 112, 190], cls="small")

col = lambda pfx, j, n=8: show(f"{pfx}-h{j}", *[f"{pfx}-{i}-{j}" for i in range(n)])

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>הגדירו את המונח <b>טאוטולוגיה</b>. '
        'האם הפסוק <span class="nobr">$\\big((p\\to q)\\wedge(q\\to r)\\big)\\to(p\\to r)$</span> הוא טאוטולוגיה?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נבנה טבלאות אמת לפסוקים עם שלושה משתנים."),
    P("ונלמד להכריע אם פסוק הוא טאוטולוגיה, סתירה, או אף אחד מהם."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">L02 · לוגיקה ושיטות הוכחה</div><h1>טבלאות אמת, טאוטולוגיה וסתירה</h1>'
         '<p>כל ההשמות, עמודה לכל תת-פסוק, ומה מחפשים בעמודה האחרונה.</p>', layout="title")

rows = Scene("rows", "כל ההשמות", [
    P("טבלת אמת עוברת על **כל** ההשמות של ערכי אמת למשתנים. כל השמה היא שורה."),
    P("עם שלושה משתנים, $p$, $q$ ו-$r$: לכל אחד שני ערכים, ולכן שתיים כפול שתיים כפול שתיים, שמונה שורות.",
      do=show("o"), say="עם שלושה משתנים, פִּי, קְיוּ ואָר: לכל אחד שני ערכים, ולכן שתיים כפול שתיים כפול שתיים, שמונה שורות."),
    P("כדי לא לשכוח שורה, כותבים בסדר קבוע: בעמודה של $p$ ארבע פעמים אמת, ואז ארבע פעמים שקר.",
      do=show("o-hi0", "o-hi1", "o-hi2", "o-hi3"),
      say="כדי לא לשכוח שורה, כותבים בסדר קבוע: בעמודה של פִּי ארבע פעמים אמת, ואז ארבע פעמים שקר."),
    P("בעמודה של $q$ זוגות: שתיים אמת, שתיים שקר. ובעמודה של $r$ מחליפים בכל שורה.",
      do=hide("o-hi0", "o-hi1", "o-hi2", "o-hi3") + show("o-c1"),
      say="בעמודה של קְיוּ זוגות: שתיים אמת, שתיים שקר. ובעמודה של אָר מחליפים בכל שורה."),
    P("ככה כל שילוב מופיע פעם אחת בדיוק, מהשורה שכולה אמת עד השורה שכולה שקר.", do=show("o-hi0", "o-hi7"),
      hold=0.3),
], stage=f'<div class="lg-stack">{TT0}</div>',
   panel=st.card("o-c0", "rule", "🔑 שלושה משתנים: $2\\cdot2\\cdot2=8$ שורות")
         + st.card("o-c1", "plain", "$p$: ארבע ארבע &nbsp;|&nbsp; $q$: שתיים שתיים &nbsp;|&nbsp; $r$: לסירוגין"))
rows.panel = rows.panel.replace('id="o-c0" class="card rule h"', 'id="o-c0" class="card rule"')

ex1 = Scene("ex1", "בונים טבלה", [
    P("נבנה את הטבלה של $S=(p\\to r)\\wedge(q\\vee\\neg r)$. עמודה לכל תת-פסוק, מהפנימי לחיצוני.",
      say="נבנה את הטבלה של אֶס, ששווה לפִּי גורר אָר, וגם, קְיוּ או לא אָר. עמודה לכל תת פסוק, מהפנימי לחיצוני."),
    P("קודם $p\\to r$. גרירה נכשלת רק מאמת לשקר: כש-$p$ אמת ו-$r$ שקר. אלה שתי שורות.", do=col("a", 3),
      say="קודם פִּי גורר אָר. גרירה נכשלת רק מאמת לשקר: כשפִּי אמת ואָר שקר. אלה שתי שורות."),
    P("עכשיו $\\neg r$: פשוט הופכים את העמודה של $r$.", do=col("a", 4),
      say="עכשיו לא אָר: פשוט הופכים את העמודה של אָר."),
    P("ואז $q\\vee\\neg r$: אמת אם לפחות אחד מהם אמת.", do=col("a", 5),
      say="ואז קְיוּ או לא אָר: אמת אם לפחות אחד מהם אמת."),
    P("ובסוף $S$ עצמו: ״וגם״ של העמודה הראשונה והשלישית. אמת רק כששתיהן אמת.", do=col("a", 6),
      say="ובסוף אֶס עצמו: וגם של העמודה הראשונה והשלישית. אמת רק כששתיהן אמת."),
    P("בעמודה של $S$ יש גם אמת וגם שקר. ולכן $S$ לא טאוטולוגיה, וגם לא סתירה.",
      do=show(*[f"a-hi{i}" for i in T1]) + show("x-c1"),
      say="בעמודה של אֶס יש גם אמת וגם שקר. ולכן אֶס לא טאוטולוגיה, וגם לא סתירה.", hold=0.4),
], stage=f'<div class="lg-stack">{TT1}</div>',
   panel=st.card("x-c0", "rule", "🔑 עמודה לכל תת-פסוק, מהפנימי לחיצוני")
         + st.card("x-c1", "ex", "יש גם אמת וגם שקר: לא טאוטולוגיה, ולא סתירה"))
ex1.panel = ex1.panel.replace('id="x-c0" class="card rule h"', 'id="x-c0" class="card rule"')

defs = Scene("defs", "טאוטולוגיה וסתירה", [
    P("**טאוטולוגיה** היא פסוק שערכו אמת בכל השורות. הדוגמה הקלאסית: $p\\vee\\neg p$.", do=show("d-1"),
      say="טאוטולוגיה היא פסוק שערכו אמת בכל השורות. הדוגמה הקלאסית: פִּי או לא פִּי."),
    P("**סתירה** היא פסוק שערכו שקר בכל השורות. למשל $(p\\vee q)\\wedge(\\neg p\\wedge\\neg q)$.", do=show("d-2"),
      say="סתירה היא פסוק שערכו שקר בכל השורות. למשל: פִּי או קְיוּ, וגם, לא פִּי וגם לא קְיוּ."),
    P("$p\\vee q$ שקר רק בשורה האחרונה, שבה שניהם שקר.", do=col("b", 2, 4),
      say="פִּי או קְיוּ שקר רק בשורה האחרונה, שבה שניהם שקר."),
    P("ו-$\\neg p\\wedge\\neg q$ אמת בדיוק בשורה הזו, ורק בה.", do=col("b", 3, 4),
      say="ולא פִּי וגם לא קְיוּ אמת בדיוק בשורה הזו, ורק בה."),
    P("אין שורה שבה שניהם אמת, ולכן ה״וגם״ שקר בכל ארבע השורות: סתירה.", do=col("b", 4, 4) + show("d-3"),
      hold=0.4),
], stage=f'<div class="lg-stack">{TT2}</div>',
   panel=st.card("d-1", "rule", "🔑 <b>טאוטולוגיה</b>: אמת בכל השורות")
         + st.card("d-2", "rule", "🔑 <b>סתירה</b>: שקר בכל השורות")
         + st.card("d-3", "ex", "$K=(p\\vee q)\\wedge(\\neg p\\wedge\\neg q)$ שקר תמיד"))

one = Scene("one", "שורה אחת מספיקה", [
    P("כדי להראות שפסוק **אינו** טאוטולוגיה, מספיקה שורה אחת שבה הוא שקר.", do=show("n-1")),
    P("למשל $(p\\vee q)\\to(p\\wedge q)$. ניקח $p$ אמת ו-$q$ שקר.", do=show("n-2"),
      say="למשל: פִּי או קְיוּ, גורר, פִּי וגם קְיוּ. ניקח פִּי אמת וקְיוּ שקר."),
    P("אז $p\\vee q$ אמת, כי $p$ אמת. אבל $p\\wedge q$ שקר, כי $q$ שקר.", do=show("n-3"),
      say="אז פִּי או קְיוּ אמת, כי פִּי אמת. אבל פִּי וגם קְיוּ שקר, כי קְיוּ שקר."),
    P("קיבלנו אמת גורר שקר, כלומר שקר. שורה אחת, והפסוק אינו טאוטולוגיה.", do=show("n-4")),
    P("אבל כדי להראות שפסוק **כן** טאוטולוגיה, צריך את כל השורות, או נימוק שאין שורה שבה הוא נכשל.",
      do=show("n-t"), hold=0.4),
], stage='<div class="lg-stack" style="gap:26px">'
         '<div id="n-2" class="lg-big h">$p=T,\\quad q=F$</div>'
         '<div id="n-3" class="lg-big h">$p\\vee q=T,\\qquad p\\wedge q=F$</div>'
         '<div id="n-4" class="lg-big h">$(p\\vee q)\\to(p\\wedge q)\\ =\\ T\\to F\\ =\\ F$</div></div>',
   panel=st.card("n-1", "rule", "🔑 <b>לא</b> טאוטולוגיה: מספיקה שורה אחת של שקר")
         + st.card("n-t", "trap", "⚠️ <b>כן</b> טאוטולוגיה: צריך את כל השורות, או נימוק שאין שורת שקר"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: הגדירו טאוטולוגיה, ובדקו אם הפסוק שעל המסך הוא טאוטולוגיה.",
      say="שאלה בסגנון מבחן: הגדירו טאוטולוגיה, ובדקו אם הפסוק שעל המסך הוא טאוטולוגיה."),
    P("ההגדרה: טאוטולוגיה היא פסוק שערכו אמת בכל השמה של ערכי אמת למשתנים שלו.", do=show("e-def")),
    P("נסמן ב-$A$ את ההנחה, $(p\\to q)\\wedge(q\\to r)$. הפסוק כולו הוא גרירה מ-$A$ ל-$p\\to r$.",
      say="נסמן באֵיי את ההנחה: פִּי גורר קְיוּ, וגם, קְיוּ גורר אָר. הפסוק כולו הוא גרירה מאֵיי לפִּי גורר אָר."),
    P("מחפשים שורה שבה הוא נכשל. גרירה נכשלת רק כש-$p\\to r$ שקר, כלומר $p$ אמת ו-$r$ שקר.",
      do=col("e", 6) + show("e-bad1", "e-bad3"),
      say="מחפשים שורה שבה הוא נכשל. גרירה נכשלת רק כשהמסקנה, פִּי גורר אָר, שקר. כלומר פִּי אמת ואָר שקר."),
    P("יש שתי שורות כאלה. בשורה שבה $q$ אמת, $q\\to r$ שקר, ולכן $A$ שקר.",
      do=col("e", 3) + col("e", 4) + show("e-mk-1-4"),
      say="יש שתי שורות כאלה. בשורה שבה קְיוּ אמת, קְיוּ גורר אָר שקר, ולכן אֵיי שקר."),
    P("ובשורה שבה $q$ שקר, $p\\to q$ שקר, ושוב $A$ שקר.", do=show("e-mk-3-3"),
      say="ובשורה שבה קְיוּ שקר, פִּי גורר קְיוּ שקר, ושוב אֵיי שקר."),
    P("אז אין שורה שבה ההנחה אמת והמסקנה שקר. הגרירה אף פעם לא נכשלת.", do=col("e", 5) + show("e-w")),
    P("והטבלה המלאה מאשרת: בעמודה האחרונה אמת בכל שמונה השורות. זו טאוטולוגיה.", do=col("e", 7) + show("e-ok"),
      hold=0.3),
    P("המלכודת: לבדוק שורה או שתיים שבהן יצא אמת, ולהכריז ״טאוטולוגיה״. צריך את **כל** השורות.", do=show("e-t"),
      hold=0.5),
], stage=f'<div class="lg-stack">{TTE}</div>',
   panel=STEM
         + st.card("e-def", "plain", "<b>טאוטולוגיה</b>: אמת בכל ההשמות")
         + st.card("e-w", "rule", "🔑 שורת כישלון חייבת $p=T,\\ r=F$, ובשתיהן $A=F$")
         + st.card("e-ok", "ex", "אמת בכל 8 השורות: <b>טאוטולוגיה</b>")
         + st.card("e-t", "trap", "⚠️ כמה שורות של אמת אינן הוכחה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: עם שלושה משתנים יש שמונה שורות, ובונים עמודה לכל תת-פסוק, מבפנים החוצה.", do=show("r-1")),
    P("טאוטולוגיה: אמת בכל השורות. סתירה: שקר בכל השורות. ויש פסוקים שאינם אף אחד מהם.", do=show("r-2")),
    P("כדי להפריך טאוטולוגיה מספיקה שורה אחת. כדי להוכיח, בודקים את כולן, או מראים שאין שורת כישלון.",
      do=show("r-3")),
    P("נתראה ברמה הבאה.", hold=0.6),
], stage='<div class="lg-stack"><div class="lg-big">$p\\vee\\neg p\\ \\equiv\\ T\\qquad\\qquad p\\wedge\\neg p\\ \\equiv\\ F$</div></div>',
   panel=st.card("r-1", "rule", "🔑 8 שורות, עמודה לכל תת-פסוק")
         + st.card("r-2", "rule", "🔑 טאוטולוגיה: כולה $T$. סתירה: כולה $F$")
         + st.card("r-3", "trap", "⚠️ להפריך: שורה אחת. להוכיח: כל השורות"))

VIDEO = Video("L02", "logic", "טבלאות אמת, טאוטולוגיה וסתירה", [title, rows, ex1, defs, one, exam, recap], bank={})
