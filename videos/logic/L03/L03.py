# -*- coding: utf-8 -*-
"""L03 · שקילות לוגית וחוקי דה-מורגן — video script (build: tools/video/vid.py L03).

Source: courses/logic/C03.js (lesson + goal). Exam anchor: original בסגנון מבחן ("define logical equivalence; check by
a truth table whether (p→q)→r ≡ p→(q→r)"), bank={}. Every real equivalence item is a quiz/boss item (22A-B-Q1a,
23A-B-Q1a, 24A-A-Q1a, 25A-A-Q1a) or a content twin of one (22A-B-Q5a = the C03-Q3 pair (p→r)∧(q→r) vs (p∨q)→r).
Not used on purpose: ¬(p→q) and its simplification (C03-Q1), ¬(p∨¬q) (C03-Q2), every pair of C03-Q3 (in particular
p→q against its converse q→p), ¬(p∧(q→r)) (C03-Q4), the lesson's (p∧q)→r ≡ p→(q→r) (twin of 22A-B-Q1a).
Worked examples (new): p→q ≡ ¬p∨q by a table; ¬(p∨(¬p∧q)) ≡ ¬p∧¬q by the laws, each step checked.
Every column and every step below is checked by brute force over all assignments.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_logic as w
import w_number_theory as wn

imp = lambda a, b: (not a) or b
N2, N3 = ["p", "q"], ["p", "q", "r"]
eq = lambda names, f, g: all(bool(f(e)) == bool(g(e)) for e in w.rows(names))

# ---------------------------------------------------------------- numbers (verified)
# the laws on the card (all checked)
assert eq(N2, lambda e: imp(e["p"], e["q"]), lambda e: (not e["p"]) or e["q"])
assert eq(N2, lambda e: not (e["p"] and e["q"]), lambda e: (not e["p"]) or (not e["q"]))
assert eq(N2, lambda e: not (e["p"] or e["q"]), lambda e: (not e["p"]) and (not e["q"]))
assert eq(N3, lambda e: e["p"] and (e["q"] or e["r"]), lambda e: (e["p"] and e["q"]) or (e["p"] and e["r"]))
assert eq(N3, lambda e: e["p"] or (e["q"] and e["r"]), lambda e: (e["p"] or e["q"]) and (e["p"] or e["r"]))
assert eq(N2, lambda e: imp(e["p"], e["q"]), lambda e: imp(not e["q"], not e["p"]))

# example 1 (table): p→q ≡ ¬p∨q
C1 = [("p\\to q", lambda e: imp(e["p"], e["q"])), ("\\neg p", lambda e: not e["p"]),
      ("\\neg p\\vee q", lambda e: (not e["p"]) or e["q"])]
assert w.values(N2, C1[0][1]) == w.values(N2, C1[2][1]) == [True, False, True, True]

# example 2 (laws): ¬(p∨(¬p∧q)) ≡ ¬p∧(¬(¬p∧q)) ≡ ¬p∧(p∨¬q) ≡ (¬p∧p)∨(¬p∧¬q) ≡ F∨(¬p∧¬q) ≡ ¬p∧¬q
steps = [lambda e: not (e["p"] or ((not e["p"]) and e["q"])),
         lambda e: (not e["p"]) and not ((not e["p"]) and e["q"]),
         lambda e: (not e["p"]) and (e["p"] or not e["q"]),
         lambda e: ((not e["p"]) and e["p"]) or ((not e["p"]) and (not e["q"])),
         lambda e: False or ((not e["p"]) and (not e["q"])),
         lambda e: (not e["p"]) and (not e["q"])]
for f, g in zip(steps, steps[1:]):
    assert eq(N2, f, g)
assert all(not ((not e["p"]) and e["p"]) for e in w.rows(N2))          # ¬p∧p is a contradiction

# exam (original): (p→q)→r  vs  p→(q→r): NOT equivalent, they differ exactly when p=F and r=F
L = lambda e: imp(imp(e["p"], e["q"]), e["r"])
R = lambda e: imp(e["p"], imp(e["q"], e["r"]))
R3 = w.rows(N3)
diff = [i for i, e in enumerate(R3) if L(e) != R(e)]
assert diff == [5, 7] and all(not R3[i]["p"] and not R3[i]["r"] for i in diff)
assert R3[5] == {"p": False, "q": True, "r": False} and L(R3[5]) is False and R(R3[5]) is True
assert all(R(e) and L(e) == e["r"] for e in R3 if not e["p"])          # p = F: the right side is T, the left is r

# ---------------------------------------------------------------- figures
TT1 = w.tt("a", N2, C1, widths=[90, 90, 150, 120, 180])
CE = [("p\\to q", lambda e: imp(e["p"], e["q"])), ("(p\\to q)\\to r", L), ("q\\to r", lambda e: imp(e["q"], e["r"])),
      ("p\\to(q\\to r)", R)]
TTE = w.tt("e", N3, CE, widths=[66, 66, 66, 120, 210, 120, 210], cls="small")
col = lambda pfx, j, n=8: show(f"{pfx}-h{j}", *[f"{pfx}-{i}-{j}" for i in range(n)])

LAWS = wn.lines("l", [
    ("1", "גרירה", "p\\to q\\ \\equiv\\ \\neg p\\vee q"),
    ("2", "דה-מורגן", "\\neg(p\\wedge q)\\ \\equiv\\ \\neg p\\vee\\neg q"),
    ("3", "", "\\neg(p\\vee q)\\ \\equiv\\ \\neg p\\wedge\\neg q"),
    ("4", "פילוג", "p\\wedge(q\\vee r)\\ \\equiv\\ (p\\wedge q)\\vee(p\\wedge r)"),
    ("5", "", "p\\vee(q\\wedge r)\\ \\equiv\\ (p\\vee q)\\wedge(p\\vee r)"),
    ("6", "קונטרה-פוזיטיב", "p\\to q\\ \\equiv\\ \\neg q\\to\\neg p"),
], cls="small")

SIMP = wn.lines("s", [
    ("0", "", "\\neg\\big(p\\vee(\\neg p\\wedge q)\\big)"),
    ("1", "דה-מורגן", "\\equiv\\ \\neg p\\wedge\\neg(\\neg p\\wedge q)"),
    ("2", "דה-מורגן", "\\equiv\\ \\neg p\\wedge(p\\vee\\neg q)"),
    ("3", "פילוג", "\\equiv\\ (\\neg p\\wedge p)\\vee(\\neg p\\wedge\\neg q)"),
    ("4", "סתירה", "\\equiv\\ F\\vee(\\neg p\\wedge\\neg q)"),
    ("5", "", "\\equiv\\ \\neg p\\wedge\\neg q"),
], cls="small")

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>הגדירו את המונח <b>שקילות לוגית</b>. '
        'בדקו בעזרת טבלת אמת אם <span class="nobr">$(p\\to q)\\to r\\ \\equiv\\ p\\to(q\\to r)$</span>.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד מתי שני פסוקים שקולים לוגית."),
    P("נבדוק שקילות בטבלת אמת, ונפשט פסוקים בעזרת חוקי דה-מורגן, הפילוג והגרירה."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">L03 · לוגיקה ושיטות הוכחה</div><h1>שקילות לוגית וחוקי דה-מורגן</h1>'
         '<p>אותה טבלת אמת, חוקי השקילות, ודוגמה נגדית בשורה אחת.</p>', layout="title")

defn = Scene("defn", "מהי שקילות", [
    P("שני פסוקים **שקולים לוגית** אם יש להם אותה טבלת אמת: בכל השמה הם מקבלים אותו ערך.", do=show("d-1")),
    P("במילים אחרות: הפסוק ״$A$ אם ורק אם $B$״ הוא טאוטולוגיה.", do=show("d-2"),
      say="במילים אחרות: הפסוק אֵיי אם ורק אם בִּי, הוא טאוטולוגיה."),
    P("שימו לב: הסימן של שקילות אינו קשר בתוך פסוק. הוא טענה **על** שני פסוקים, שאפשר לבדוק בטבלה."),
    P("נבדוק את השקילות החשובה ביותר: $p\\to q$ מול $\\neg p\\vee q$.",
      say="נבדוק את השקילות החשובה ביותר: פִּי גורר קְיוּ, מול לא פִּי או קְיוּ."),
    P("עמודת הגרירה: שקר רק בשורה של אמת ושקר.", do=col("a", 2, 4),
      say="עמודת הגרירה: שקר רק בשורה של אמת ושקר."),
    P("עכשיו $\\neg p$, ואז $\\neg p\\vee q$: שקר רק כש-$\\neg p$ שקר וגם $q$ שקר. זו אותה שורה.",
      do=col("a", 3, 4) + col("a", 4, 4),
      say="עכשיו לא פִּי, ואז לא פִּי או קְיוּ: שקר רק כשלא פִּי שקר וגם קְיוּ שקר. זו אותה שורה."),
    P("העמודות שוות בכל ארבע השורות, ולכן $p\\to q\\equiv\\neg p\\vee q$. את זה נשתמש לפשט גרירות.",
      do=show(*[f"a-mk-{i}-2" for i in range(4)], *[f"a-mk-{i}-4" for i in range(4)], "d-3"),
      say="העמודות שוות בכל ארבע השורות, ולכן פִּי גורר קְיוּ שקול ללא פִּי או קְיוּ. בזה נשתמש כדי לפשט גרירות.",
      hold=0.4),
], stage=f'<div class="lg-stack">{TT1}</div>',
   panel=st.card("d-1", "rule", "🔑 $A\\equiv B$: אותו ערך <b>בכל</b> שורה")
         + st.card("d-2", "plain", "שקול: $A\\leftrightarrow B$ הוא טאוטולוגיה")
         + st.card("d-3", "ex", "$p\\to q\\ \\equiv\\ \\neg p\\vee q$"))

laws = Scene("laws", "חוקי השקילות", [
    P("את השקילויות הבסיסיות בודקים פעם אחת בטבלה, ואחר כך משתמשים בהן בלי טבלה.", do=show("l-1")),
    P("דה-מורגן: השלילה של ״וגם״ היא ״או״ של השלילות.", do=show("l-2"),
      say="דה מורגן: השלילה של וגם היא או של השלילות."),
    P("והשלילה של ״או״ היא ״וגם״ של השלילות. מחליפים את הקשר, ושוללים **כל** חלק.", do=show("l-3", "w-1"),
      say="והשלילה של או היא וגם של השלילות. מחליפים את הקשר, ושוללים כל חלק."),
    P("פילוג: ״וגם״ מתפלג על ״או״, וגם ״או״ מתפלג על ״וגם״, כמו כפל על חיבור.", do=show("l-4", "l-5"),
      say="פילוג: וגם מתפלג על או, וגם או מתפלג על וגם, כמו כפל על חיבור."),
    P("וקונטרה-פוזיטיב: גרירה שקולה לגרירה מהשלילה של המסקנה, לשלילה של ההנחה.", do=show("l-6")),
    P("והשלילה הכפולה מתבטלת: לא לא $p$ הוא פשוט $p$.", do=show("w-2"),
      say="והשלילה הכפולה מתבטלת: לא לא פִּי הוא פשוט פִּי.", hold=0.4),
], stage=f'<div class="lg-stack">{LAWS}</div>',
   panel=st.card("w-1", "rule", "🔑 דה-מורגן: מחליפים $\\wedge\\leftrightarrow\\vee$ ושוללים כל חלק")
         + st.card("w-2", "plain", "$\\neg\\neg p\\equiv p$"))

simp = Scene("simp", "מפשטים בלי טבלה", [
    P("נפשט את $\\neg\\big(p\\vee(\\neg p\\wedge q)\\big)$, צעד אחר צעד, וכל צעד עם החוק שלו.", do=show("s-0"),
      say="נפשט את: לא, בסוגריים, פִּי או, לא פִּי וגם קְיוּ. צעד אחר צעד, וכל צעד עם החוק שלו."),
    P("דה-מורגן על ה״או״ החיצוני: מקבלים ״לא $p$״, וגם השלילה של הסוגריים.", do=show("s-1"),
      say="דה מורגן על האו החיצוני: מקבלים לא פִּי, וגם השלילה של הסוגריים."),
    P("שוב דה-מורגן, על ה״וגם״ שבפנים: לא לא $p$ הוא $p$, ולכן נקבל $p\\vee\\neg q$.", do=show("s-2"),
      say="שוב דה מורגן, על הוגם שבפנים: לא לא פִּי הוא פִּי, ולכן נקבל פִּי או לא קְיוּ."),
    P("עכשיו פילוג: ״לא $p$״ נכנס לכל אחד מצדי ה״או״.", do=show("s-3"),
      say="עכשיו פילוג: לא פִּי נכנס לכל אחד מצדי האו."),
    P("החלק $\\neg p\\wedge p$ הוא סתירה, הוא תמיד שקר. ושקר ״או״ משהו, הוא המשהו עצמו.", do=show("s-4", "s-5"),
      say="החלק לא פִּי וגם פִּי הוא סתירה, הוא תמיד שקר. ושקר או משהו, הוא המשהו עצמו."),
    P("קיבלנו $\\neg p\\wedge\\neg q$: הפסוק אמת רק כששניהם שקר. ואפשר לבדוק את זה בטבלה של ארבע שורות.",
      do=show("s-ok"),
      say="קיבלנו לא פִּי וגם לא קְיוּ: הפסוק אמת רק כששניהם שקר. ואפשר לבדוק את זה בטבלה של ארבע שורות.",
      hold=0.4),
], stage=f'<div class="lg-stack">{SIMP}</div>',
   panel=st.card("s-r", "rule", "🔑 כל שורה: חוק אחד, וכותבים את שמו")
         + st.card("s-ok", "ex", "$\\neg\\big(p\\vee(\\neg p\\wedge q)\\big)\\equiv\\neg p\\wedge\\neg q$"))
simp.panel = simp.panel.replace('id="s-r" class="card rule h"', 'id="s-r" class="card rule"')

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: הגדירו שקילות לוגית, ובדקו בטבלה אם שתי הגרירות שעל המסך שקולות."),
    P("ההגדרה: שני פסוקים שקולים לוגית אם בכל השמה של ערכי אמת יש להם אותו ערך.", do=show("e-def")),
    P("צד שמאל: קודם $p\\to q$, ואז הגרירה ממנו ל-$r$.", do=col("e", 3) + col("e", 4),
      say="צד שמאל: קודם פִּי גורר קְיוּ, ואז הגרירה ממנו לאָר."),
    P("צד ימין: קודם $q\\to r$, ואז הגרירה מ-$p$ אליו.", do=col("e", 5) + col("e", 6),
      say="צד ימין: קודם קְיוּ גורר אָר, ואז הגרירה מפִּי אליו."),
    P("משווים שורה-שורה. בשתי שורות הערכים שונים: כש-$p$ שקר וגם $r$ שקר.", do=show("e-bad5", "e-bad7"),
      say="משווים שורה שורה. בשתי שורות הערכים שונים: כשפִּי שקר וגם אָר שקר."),
    P("למשל $p$ שקר, $q$ אמת, $r$ שקר. משמאל: $p\\to q$ אמת, ואמת גורר שקר הוא שקר.",
      do=show("e-mk-5-4"),
      say="למשל פִּי שקר, קְיוּ אמת, אָר שקר. משמאל: פִּי גורר קְיוּ אמת, ואמת גורר שקר הוא שקר."),
    P("ומימין: ההנחה $p$ שקרית, ולכן הגרירה אמת. שורה אחת שונה מספיקה: הפסוקים **אינם** שקולים.",
      do=show("e-mk-5-6", "e-ok"),
      say="ומימין: ההנחה פִּי שקרית, ולכן הגרירה אמת. שורה אחת שונה מספיקה: הפסוקים אינם שקולים.", hold=0.3),
    P("ואפשר גם להבין למה. כש-$p$ שקר, צד ימין אמת תמיד, כי ההנחה שלו שקרית.", do=show("e-why"),
      say="ואפשר גם להבין למה. כשפִּי שקר, צד ימין אמת תמיד, כי ההנחה שלו שקרית."),
    P("אבל בצד שמאל, $p\\to q$ אמת, ולכן כל הגרירה שווה פשוט ל-$r$. וכש-$r$ שקר, שני הצדדים נפרדים.",
      say="אבל בצד שמאל, פִּי גורר קְיוּ אמת, ולכן כל הגרירה שווה פשוט לאָר. וכשאָר שקר, שני הצדדים נפרדים."),
    P("המלכודת: להזיז סוגריים בגרירה כמו ב״וגם״. ב״וגם״ ובאו מותר, בגרירה אסור.", do=show("e-t"),
      say="המלכודת: להזיז סוגריים בגרירה כמו בוגם. בוגם ובאו מותר, בגרירה אסור.", hold=0.5),
], stage=f'<div class="lg-stack">{TTE}</div>',
   panel=STEM
         + st.card("e-def", "plain", "<b>שקולים</b>: אותו ערך בכל השמה")
         + st.card("e-ok", "ex", "$p=F,\\ q=T,\\ r=F$: משמאל $F$, מימין $T$. <b>לא שקולים</b>")
         + st.card("e-why", "plain", "כש-$p=F$: מימין תמיד $T$, משמאל בדיוק $r$")
         + st.card("e-t", "trap", "⚠️ בגרירה הסוגריים משנים את הפסוק"))

# the trap: ∧ and ∨ are associative, → is not (checked)
assert eq(N3, lambda e: (e["p"] and e["q"]) and e["r"], lambda e: e["p"] and (e["q"] and e["r"]))
assert eq(N3, lambda e: (e["p"] or e["q"]) or e["r"], lambda e: e["p"] or (e["q"] or e["r"]))

recap = Scene("recap", "סיכום", [
    P("לסיכום: שקולים לוגית פירושו אותה עמודה בטבלת האמת, בכל השורות.", do=show("r-1")),
    P("כדי להראות **אי**-שקילות מספיקה שורה אחת שבה הערכים שונים. היא הדוגמה הנגדית.", do=show("r-2")),
    P("ובלי טבלה: מפשטים עם גרירה, דה-מורגן ופילוג, וכותבים ליד כל צעד את החוק.", do=show("r-3")),
    P("נתראה ברמה הבאה.", hold=0.6),
], stage='<div class="lg-stack"><div class="lg-big">$p\\to q\\ \\equiv\\ \\neg p\\vee q\\ \\equiv\\ \\neg q\\to\\neg p$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $A\\equiv B$: אותה עמודה")
         + st.card("r-2", "trap", "⚠️ שורה אחת שונה: לא שקולים")
         + st.card("r-3", "rule", "🔑 גרירה, דה-מורגן, פילוג"))

VIDEO = Video("L03", "logic", "שקילות לוגית וחוקי דה-מורגן", [title, defn, laws, simp, exam, recap], bank={})
