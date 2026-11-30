# -*- coding: utf-8 -*-
"""L04 · צורות נורמליות: DNF ו-CNF — video script (build: tools/video/vid.py L04).

Source: courses/logic/C04.js (lesson + goal). Exam anchor: original בסגנון מבחן ("define CNF; find the CNF and the
DNF of (q→p)∧(p∨r) by a truth table"), bank={}. Every real normal-form item is a quiz/boss item (19A-A-Q1f,
25A-B-Q1a, 22A-A-Q1a, 24A-A-Q4b) or a content twin of one (19A-B-Q1f, 19S-A-Q1f = 24A-A-Q4b; 22A-A-Q5a, 23A-A-Q1a =
the formula of 22A-A-Q1a).
Not used on purpose: the C04-Q1 options, (p∨q)∧¬r (C04-Q2), the clause of the row p=T,q=F,r=T (C04-Q3: no false row
of the examples is that row), p↔q (C04-Q4), the lesson's p→q, and the bank formulas above.
Worked examples (new): (p∨q)→¬p (2 variables: DNF and CNF); (q→p)∧(p∨r) (3 variables: 3 clauses, 5 terms).
Every form below is built from the brute-force table and checked equivalent to its formula on every assignment.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_logic as w

imp = lambda a, b: (not a) or b


def lit(n, v, neg_true):
    """the literal of variable n with value v: in a DNF term (neg_true=False) n if v else ¬n; in a CNF clause flipped"""
    return ("\\neg " + n) if (v if neg_true else not v) else n


def term(names, e):
    return "\\wedge ".join(lit(n, e[n], False) for n in names)


def clause(names, e):
    return "\\vee ".join(lit(n, e[n], True) for n in names)


def ev_term(names, e0):
    return lambda e: all(e[n] == e0[n] for n in names)


def ev_clause(names, e0):
    return lambda e: any(e[n] != e0[n] for n in names)


def forms(names, f):
    R = w.rows(names)
    T = [e for e in R if f(e)]
    F = [e for e in R if not f(e)]
    dnf = lambda e: any(ev_term(names, t)(e) for t in T)
    cnf = lambda e: all(ev_clause(names, c)(e) for c in F)
    assert all(dnf(e) == f(e) == cnf(e) for e in R)                     # both forms are equivalent to f
    for t in T:                                                          # a term is true exactly in its row
        assert [ev_term(names, t)(e) for e in R].count(True) == 1
    for c in F:                                                          # a clause is false exactly in its row
        assert [ev_clause(names, c)(e) for e in R].count(False) == 1
    return T, F


# ---------------------------------------------------------------- numbers (verified)
N2, N3 = ["p", "q"], ["p", "q", "r"]
f1 = lambda e: imp(e["p"] or e["q"], not e["p"])
T1, F1 = forms(N2, f1)
assert [term(N2, e) for e in T1] == ["\\neg p\\wedge q", "\\neg p\\wedge \\neg q"]
assert [clause(N2, e) for e in F1] == ["\\neg p\\vee \\neg q", "\\neg p\\vee q"]
assert all(f1(e) == (not e["p"]) for e in w.rows(N2))                    # the whole formula is just ¬p

fe = lambda e: imp(e["q"], e["p"]) and (e["p"] or e["r"])
TE, FE = forms(N3, fe)
R3 = w.rows(N3)
TI = [i for i, e in enumerate(R3) if fe(e)]
FI = [i for i, e in enumerate(R3) if not fe(e)]
assert TI == [0, 1, 2, 3, 6] and FI == [4, 5, 7]
assert [clause(N3, R3[i]) for i in FI] == ["p\\vee \\neg q\\vee \\neg r", "p\\vee \\neg q\\vee r", "p\\vee q\\vee r"]
assert {"p": True, "q": False, "r": True} not in [R3[i] for i in FI]       # not the C04-Q3 row

# ---------------------------------------------------------------- figures
NOTE1 = {i: f'$({term(N2, e)})$' if f1(e) else f'$({clause(N2, e)})$' for i, e in enumerate(w.rows(N2))}
C1 = [("p\\vee q", lambda e: e["p"] or e["q"]), ("\\neg p", lambda e: not e["p"]), ("S", f1)]
TT1 = w.tt("a", N2, C1, widths=[80, 80, 130, 110, 90], notes=NOTE1)
NOTEE = {i: f'$({term(N3, e)})$' if fe(e) else f'$({clause(N3, e)})$' for i, e in enumerate(R3)}
CE = [("q\\to p", lambda e: imp(e["q"], e["p"])), ("p\\vee r", lambda e: e["p"] or e["r"]), ("S", fe)]
TTE = w.tt("e", N3, CE, widths=[60, 60, 60, 110, 110, 70], notes=NOTEE, cls="small")
col = lambda pfx, j, n: show(f"{pfx}-h{j}", *[f"{pfx}-{i}-{j}" for i in range(n)])

CNF_E = "\\wedge".join(f"({clause(N3, R3[i])})" for i in FI)
DNF_E = "\\vee".join(f"({term(N3, R3[i])})" for i in TI)

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>הגדירו את המונח <b>צורת CNF</b>. '
        'מצאו בעזרת טבלת אמת את צורת ה-CNF ואת צורת ה-DNF של <span class="nobr">$S=(q\\to p)\\wedge(p\\vee r)$</span>.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכתוב כל פסוק בשתי צורות קבועות: DNF ו-CNF."),
    P("נראה איך קוראים אותן ישר מתוך טבלת האמת, ואיזו שורה נותנת מה."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">L04 · לוגיקה ושיטות הוכחה</div><h1>צורות נורמליות: DNF ו-CNF</h1>'
         '<p>איבר לכל שורת אמת, פסוקית לכל שורת שקר.</p>', layout="title")

defs = Scene("defs", "מה זה DNF ו-CNF", [
    P("**ליטרל** הוא משתנה, או שלילה של משתנה. למשל $p$, או $\\neg q$.", do=show("d-1"),
      say="ליטרל הוא משתנה, או שלילה של משתנה. למשל פִּי, או לא קְיוּ."),
    P("ב**DNF** כותבים ״או״ של איברים, וכל איבר הוא ״וגם״ של ליטרלים.", do=show("d-2", "f-1"),
      say="בדִּי אֶן אֶף כותבים או של איברים, וכל איבר הוא וגם של ליטרלים."),
    P("ב**CNF** להפך: ״וגם״ של פסוקיות, וכל פסוקית היא ״או״ של ליטרלים.", do=show("d-3", "f-2"),
      say="בסִי אֶן אֶף להפך: וגם של פסוקיות, וכל פסוקית היא או של ליטרלים."),
    P("ובשתי הצורות אין גרירה, ואין שלילה על סוגריים: שלילה רק על משתנה בודד.", do=show("d-t"), hold=0.4),
], stage='<div class="lg-stack" style="gap:34px">'
         '<div id="f-1" class="lg-row h"><span class="lg-chip">DNF</span>'
         '<span class="lg-big">$(\\neg p\\wedge q)\\vee(p\\wedge q\\wedge\\neg r)$</span></div>'
         '<div id="f-2" class="lg-row h"><span class="lg-chip">CNF</span>'
         '<span class="lg-big">$(p\\vee r)\\wedge(\\neg q\\vee\\neg r)$</span></div></div>',
   panel=st.card("d-1", "plain", "<b>ליטרל</b>: $p$ או $\\neg p$")
         + st.card("d-2", "rule", "🔑 <b>DNF</b>: $\\vee$ של איברי $\\wedge$")
         + st.card("d-3", "rule", "🔑 <b>CNF</b>: $\\wedge$ של פסוקיות $\\vee$")
         + st.card("d-t", "trap", "⚠️ בלי $\\to$, ובלי $\\neg$ על סוגריים"))

TRUE1 = [i for i, e in enumerate(w.rows(N2)) if f1(e)]
FALSE1 = [i for i, e in enumerate(w.rows(N2)) if not f1(e)]
assert TRUE1 == [2, 3] and FALSE1 == [0, 1]
ex = Scene("ex", "מהטבלה לצורה", [
    P("ניקח $S=(p\\vee q)\\to\\neg p$, ונבנה את הטבלה שלו.", do=col("a", 2, 4) + col("a", 3, 4),
      say="ניקח את אֶס, ששווה לפִּי או קְיוּ, גורר לא פִּי. ונבנה את הטבלה שלו."),
    P("$S$ שקר בשתי השורות הראשונות, שבהן $p$ אמת: אמת גורר שקר. ובשתי האחרות הוא אמת.", do=col("a", 4, 4),
      say="אֶס שקר בשתי השורות הראשונות, שבהן פִּי אמת: אמת גורר שקר. ובשתי האחרות הוא אמת."),
    P("DNF: לכל שורה שבה $S$ **אמת**, כותבים ״וגם״ שמתאר אותה בדיוק.", do=show("a-hi2", "a-hi3"),
      say="דִּי אֶן אֶף: לכל שורה שבה אֶס אמת, כותבים וגם שמתאר אותה בדיוק."),
    P("ערך אמת נכתב כמו שהוא, וערך שקר נכתב עם שלילה. כך האיבר אמת בשורה שלו, ורק בה.",
      do=show("a-note2", "a-note3")),
    P("ומחברים את האיברים ב״או״: $S$ אמת בדיוק כשאחת מהשורות האלה מתקיימת.", do=show("x-dnf"),
      say="ומחברים את האיברים באו: אֶס אמת בדיוק כשאחת מהשורות האלה מתקיימת."),
    P("CNF: לכל שורה שבה $S$ **שקר**, כותבים פסוקית ״או״ ששקרית בדיוק בשורה הזו.",
      do=hide("a-hi2", "a-hi3") + show("a-bad0", "a-bad1"),
      say="סִי אֶן אֶף: לכל שורה שבה אֶס שקר, כותבים פסוקית או, ששקרית בדיוק בשורה הזו."),
    P("כאן הופכים: ערך אמת נכתב עם שלילה, וערך שקר בלי. כך כל ליטרל בפסוקית שקר בשורה שלה.",
      do=show("a-note0", "a-note1")),
    P("ומחברים ב״וגם״: $S$ אמת בדיוק כשלא נמצאים באף שורת שקר.", do=show("x-cnf"),
      say="ומחברים בוגם: אֶס אמת בדיוק כשלא נמצאים באף שורת שקר."),
    P("ושימו לב: שתי הצורות שקולות ל-$S$, ובעצם $S$ שקול פשוט ל-$\\neg p$.", do=show("x-c"),
      say="ושימו לב: שתי הצורות שקולות לאֶס, ובעצם אֶס שקול פשוט ללא פִּי.", hold=0.4),
], stage=f'<div class="lg-stack" style="align-items:flex-start">{TT1}</div>',
   panel=st.card("x-dnf", "ex", "<b>DNF</b>: $(\\neg p\\wedge q)\\vee(\\neg p\\wedge\\neg q)$")
         + st.card("x-cnf", "ex", "<b>CNF</b>: $(\\neg p\\vee\\neg q)\\wedge(\\neg p\\vee q)$")
         + st.card("x-c", "plain", "ובקיצור: $S\\equiv\\neg p$"))

CHK_ROWS = w.rows(N2)
assert not ev_clause(N2, CHK_ROWS[0])(CHK_ROWS[0]) and all(ev_clause(N2, CHK_ROWS[0])(e) for e in CHK_ROWS[1:])
assert ev_term(N2, CHK_ROWS[2])(CHK_ROWS[2]) and not any(ev_term(N2, CHK_ROWS[2])(e) for i, e in enumerate(CHK_ROWS) if i != 2)
check = Scene("check", "בדיקה", [
    P("איך בודקים שפסוקית נכונה? מציבים את השורה שלה. הפסוקית $\\neg p\\vee\\neg q$ באה מהשורה שבה שניהם אמת.",
      do=show("k-1"),
      say="איך בודקים שפסוקית נכונה? מציבים את השורה שלה. הפסוקית לא פִּי או לא קְיוּ, באה מהשורה שבה שניהם אמת."),
    P("שם כל ליטרל שקר, ולכן ה״או״ שקר. ובכל שורה אחרת לפחות ליטרל אחד אמת, וה״או״ אמת.", do=show("k-2"),
      say="שם כל ליטרל שקר, ולכן האו שקר. ובכל שורה אחרת לפחות ליטרל אחד אמת, והאו אמת."),
    P("ובאותו אופן האיבר $\\neg p\\wedge q$ אמת רק בשורה שבה $p$ שקר ו-$q$ אמת. בכל שורה אחרת ליטרל אחד נכשל.",
      do=show("k-3"),
      say="ובאותו אופן, האיבר לא פִּי וגם קְיוּ, אמת רק בשורה שבה פִּי שקר וקְיוּ אמת. בכל שורה אחרת ליטרל אחד נכשל."),
    P("ועוד טיפ: אם רוב השורות אמת, ה-CNF קצר יותר. אם רובן שקר, ה-DNF קצר יותר. אבל השאלה קובעת איזו צורה לכתוב.",
      do=show("k-tip"),
      say="ועוד טיפ: אם רוב השורות אמת, הסִי אֶן אֶף קצר יותר. אם רובן שקר, הדִּי אֶן אֶף קצר יותר. אבל השאלה קובעת איזו צורה לכתוב.",
      hold=0.4),
], stage='<div class="lg-stack" style="gap:30px">'
         '<div id="k-1" class="lg-big h">$p=T,\\ q=T:\\quad \\neg p\\vee\\neg q\\ =\\ F\\vee F\\ =\\ F$</div>'
         '<div id="k-2" class="lg-chip h">בכל שורה אחרת: $\\neg p\\vee\\neg q=T$</div>'
         '<div id="k-3" class="lg-big h">$p=F,\\ q=T:\\quad \\neg p\\wedge q\\ =\\ T\\wedge T\\ =\\ T$</div></div>',
   panel=st.card("k-r", "rule", "🔑 פסוקית: שקר <b>רק</b> בשורה שלה. איבר: אמת <b>רק</b> בשורה שלו")
         + st.card("k-tip", "plain", "הרבה שורות אמת: CNF קצר. הרבה שורות שקר: DNF קצר"))
check.panel = check.panel.replace('id="k-r" class="card rule h"', 'id="k-r" class="card rule"')

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: הגדירו צורת CNF, ומצאו CNF ו-DNF של הפסוק שעל המסך, בעזרת טבלת אמת.",
      say="שאלה בסגנון מבחן: הגדירו צורת סִי אֶן אֶף, ומצאו סִי אֶן אֶף ודִּי אֶן אֶף של הפסוק שעל המסך, בעזרת טבלת אמת."),
    P("ההגדרה: פסוק בצורת CNF הוא ״וגם״ של פסוקיות, שכל אחת מהן היא ״או״ של ליטרלים.", do=show("e-def"),
      say="ההגדרה: פסוק בצורת סִי אֶן אֶף הוא וגם של פסוקיות, שכל אחת מהן היא או של ליטרלים."),
    P("הטבלה: $q\\to p$ נכשל רק כש-$q$ אמת ו-$p$ שקר. ו-$p\\vee r$ שקר רק כששניהם שקר.",
      do=col("e", 3, 8) + col("e", 4, 8),
      say="הטבלה: קְיוּ גורר פִּי נכשל רק כשקְיוּ אמת ופִּי שקר. ופִּי או אָר שקר רק כששניהם שקר."),
    P("ו-$S$ הוא ״וגם״ של שתי העמודות: שקר בשלוש שורות, ואמת בחמש.", do=col("e", 5, 8),
      say="ואֶס הוא וגם של שתי העמודות: שקר בשלוש שורות, ואמת בחמש."),
    P("CNF: שלוש שורות שקר, ולכן שלוש פסוקיות. בכל שורה הופכים את הערכים.",
      do=show(*[f"e-bad{i}" for i in FI], *[f"e-note{i}" for i in FI]),
      say="סִי אֶן אֶף: שלוש שורות שקר, ולכן שלוש פסוקיות. בכל שורה הופכים את הערכים."),
    P("למשל בשורה שבה $p$ שקר, $q$ אמת ו-$r$ אמת: הפסוקית היא $p\\vee\\neg q\\vee\\neg r$.", do=show("e-mk-4-5"),
      say="למשל בשורה שבה פִּי שקר, קְיוּ אמת ואָר אמת: הפסוקית היא פִּי, או לא קְיוּ, או לא אָר."),
    P("מחברים את שלוש הפסוקיות ב״וגם״, וזו צורת ה-CNF.", do=show("e-cnf"),
      say="מחברים את שלוש הפסוקיות בוגם, וזו צורת הסִי אֶן אֶף."),
    P("DNF: חמש שורות אמת, ולכן חמישה איברים, ובהם הערכים כמו שהם.",
      do=hide(*[f"e-bad{i}" for i in FI], "e-mk-4-5") + show(*[f"e-hi{i}" for i in TI], *[f"e-note{i}" for i in TI]),
      say="דִּי אֶן אֶף: חמש שורות אמת, ולכן חמישה איברים, ובהם הערכים כמו שהם."),
    P("מחברים אותם ב״או״. כאן ה-CNF קצר יותר, כי יש פחות שורות שקר.", do=show("e-dnf"),
      say="מחברים אותם באו. כאן הסִי אֶן אֶף קצר יותר, כי יש פחות שורות שקר.", hold=0.3),
    P("המלכודת: לבנות CNF משורות האמת, או לשכוח להפוך את הערכים. מספר הפסוקיות שווה למספר שורות השקר.",
      do=show("e-t"), hold=0.5),
], stage=f'<div class="lg-stack" style="align-items:flex-start;gap:16px">{TTE}'
         f'<div id="e-cnf" class="h" style="font-size:25px;direction:ltr">CNF: ${CNF_E}$</div>'
         f'<div id="e-dnf" class="h" style="font-size:22px;direction:ltr">DNF: ${DNF_E}$</div></div>',
   panel=STEM
         + st.card("e-def", "plain", "<b>CNF</b>: $\\wedge$ של פסוקיות, כל אחת $\\vee$ של ליטרלים")
         + st.card("e-t", "trap", "⚠️ פסוקיות CNF = שורות <b>השקר</b>, עם ערכים <b>הפוכים</b>"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: DNF הוא ״או״ של איברי ״וגם״, איבר אחד לכל שורת אמת, עם הערכים כמו שהם.", do=show("r-1"),
      say="לסיכום: דִּי אֶן אֶף הוא או של איברי וגם, איבר אחד לכל שורת אמת, עם הערכים כמו שהם."),
    P("CNF הוא ״וגם״ של פסוקיות ״או״, פסוקית אחת לכל שורת שקר, עם הערכים הפוכים.", do=show("r-2"),
      say="סִי אֶן אֶף הוא וגם של פסוקיות או, פסוקית אחת לכל שורת שקר, עם הערכים הפוכים."),
    P("ותמיד בודקים: כמה שורות אמת, וכמה שורות שקר. נתראה ברמה הבאה.", do=show("r-3"), hold=0.6),
], stage='<div class="lg-stack"><div class="lg-big">$T\\ \\mapsto\\ \\text{DNF}\\qquad\\qquad F\\ \\mapsto\\ \\text{CNF}$</div></div>',
   panel=st.card("r-1", "rule", "🔑 <b>DNF</b>: שורות אמת, ערכים כמו שהם")
         + st.card("r-2", "rule", "🔑 <b>CNF</b>: שורות שקר, ערכים הפוכים")
         + st.card("r-3", "trap", "⚠️ לא מערבבים: CNF לא נבנה משורות האמת"))

VIDEO = Video("L04", "logic", "צורות נורמליות: DNF ו-CNF", [title, defs, ex, check, exam, recap], bank={})
