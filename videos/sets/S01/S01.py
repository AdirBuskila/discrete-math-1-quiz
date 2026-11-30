# -*- coding: utf-8 -*-
"""S01 · שייכות, הכלה והקבוצה הריקה — video script (build: tools/video/vid.py S01).

Source: courses/sets/C01.js (lesson + goal). Exam anchor: original בסגנון מבחן (A={1,{2,3},{{4}}}: which of five claims
about membership / inclusion / size are true), bank={}. The only bank items on membership are quiz items or boss twins.
Not used on purpose: every C01 quiz set and claim ({∅,{∅},{1,2,3},1,{1,2,3}}, A={1,{2},{1,3}}, ∅∈∅, the four equal-pairs,
A={1,2,{1,2}}) and the lesson set {1,{1},{1,2}}.
Worked examples (new): A={5,{6},{5,6},∅} (count, six claims), ∅ versus {∅}, {4,7,4}={7,4}, X={3,9} against Y={9,3,9} and
Z={3,{9}}. Every verdict below is computed on frozensets (a set of sets), not typed by hand.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_sets as w

E = lambda *xs: frozenset(xs)
EMPTY = E()

# ---------------------------------------------------------------- numbers (verified)
S6, S56 = E(6), E(5, 6)
A = E(5, S6, S56, EMPTY)
assert len(A) == 4 and 6 not in A and S6 in A and S56 in A and EMPTY in A
claims = {"mc1": (5 in A, "$5\\in A$"), "mc2": (6 in A, "$6\\in A$"), "mc3": (S6 in A, "$\\{6\\}\\in A$"),
          "mc4": (S6 <= A, "$\\{6\\}\\subseteq A$"), "mc5": (E(5) <= A, "$\\{5\\}\\subseteq A$"),
          "mc6": (E(S6) <= A, "$\\{\\{6\\}\\}\\subseteq A$")}
assert [v for v, _ in claims.values()] == [True, False, True, False, True, True]
assert (E(5) in A) is False and (S56 <= A) is False and (EMPTY <= A) is True
# the empty set and the set that holds it
assert len(EMPTY) == 0 and len(E(EMPTY)) == 1 and EMPTY != E(EMPTY)
Z = E(5, 6)
assert (EMPTY <= Z) is True and (EMPTY in Z) is False
# repetitions and order
assert E(4, 7, 4) == E(7, 4)
# equality = two inclusions
X, Y, ZZ = E(3, 9), E(9, 3, 9), E(3, E(9))
assert X <= Y and Y <= X and X == Y
assert not (X <= ZZ) and X != ZZ and E(9) != 9
# the exam
B = E(1, E(2, 3), E(E(4)))
ex = {"xq1": (E(2, 3) in B, "$\\{2,3\\}\\in A$"), "xq2": (E(2, 3) <= B, "$\\{2,3\\}\\subseteq A$"),
      "xq3": (E(E(4)) <= B, "$\\{\\{4\\}\\}\\subseteq A$"), "xq4": (E(E(E(4))) <= B, "$\\{\\{\\{4\\}\\}\\}\\subseteq A$"),
      "xq5": (len(B) == 3, "$|A|=3$")}
assert [v for v, _ in ex.values()] == [True, False, False, True, True]
assert (E(4) in B) is False and (E(E(4)) in B) is True and (2 in B) is False and (3 in B) is False

# ---------------------------------------------------------------- figures
ROW = lambda d: "".join(w.verdict_row(k, t, v) for k, (v, t) in d.items())
BAG_A = w.bag("a", ["$5$", ["$6$"], ["$5$", "$6$"], []])
IDEA = ('<div class="st-col" style="gap:34px"><div id="e1" class="st-big">$\\{4,7,4\\}$</div>'
        '<div class="st-big" style="font-size:34px;color:var(--muted)">=</div><div id="e2" class="h st-big">$\\{7,4\\}$</div>'
        '<div id="e3" class="h st-col" style="gap:14px"><div class="st-cap2">איבר יכול להיות קבוצה:</div>'
        + w.bag("i", ["$5$", ["$6$"], ["$5$", "$6$"], []]) + '</div></div>')
EMP = ('<div class="st-col" style="gap:30px">'
       '<div class="st-row"><div id="p0" class="st-big">' + w.bag("z", []) + '</div></div>'
       '<div id="p1" class="h st-row">' + w.bag("y", [[]]) + '</div>'
       '<div class="st-col" style="width:100%;gap:14px">'
       + w.verdict_row("q1", "$\\varnothing\\subseteq\\{5,6\\}$", True)
       + w.verdict_row("q2", "$\\varnothing\\in\\{5,6\\}$", False) + '</div></div>')
EQ = '<div class="st-col" style="width:100%;gap:12px">' + "".join([
    w.verdict_row("w1", "$X=\\{3,9\\},\\ Y=\\{9,3,9\\}:\\ X\\subseteq Y$", True),
    w.verdict_row("w2", "$Y\\subseteq X$", True),
    w.verdict_row("w3", "$X=Y$", True),
    w.verdict_row("w4", "$Z=\\{3,\\{9\\}\\}:\\ X\\subseteq Z$", False),
    w.verdict_row("w5", "$X=Z$", False)]) + '</div>'
STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>תהי <span class="nobr">$A=\\{1,\\{2,3\\},\\{\\{4\\}\\}\\}$</span>. '
        'קבעו אילו מהטענות נכונות: שייכות, הכלה וגודל.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד את היסודות של קבוצות: מה זה איבר, מה זו הכלה, ולמה אלה שני דברים שונים."),
    P("נספור איברים בקבוצה שאיבריה הם קבוצות, ונבדוק מתי שתי קבוצות שוות."),
    P("ובסוף נפתור שאלה בסגנון מבחן, עם מלכודת של קבוצה בתוך קבוצה.", hold=0.4),
], stage='<div class="kicker">S01 · קבוצות וקבוצת חזקה</div><h1>שייכות, הכלה והקבוצה הריקה</h1>'
         '<p>מה איבר, מה תת-קבוצה, ומה ההבדל ביניהם.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("קבוצה נקבעת רק לפי האיברים שלה. הסדר לא משנה, וגם חזרות לא משנות.", do=show("c1")),
    P("ולכן הקבוצה $\\{4,7,4\\}$ היא אותה קבוצה כמו $\\{7,4\\}$.", do=show("e2"),
      say="ולכן הקבוצה ארבע, שבע, ארבע, היא אותה קבוצה כמו שבע, ארבע."),
    P("וזה החלק החשוב: איבר של קבוצה יכול להיות בעצמו קבוצה.", do=show("e3", "c2")),
    P("למשל כאן: המספר חמש, אחר כך קבוצה שבה רק שש, אחר כך קבוצה עם חמש ושש, ובסוף הקבוצה הריקה.",
      say="למשל כאן: המספר חמש, אחר כך קבוצה שבה רק שש, אחר כך קבוצה עם חמש ושש, ובסוף הקבוצה הריקה."),
    P("אלה ארבעה איברים שונים, ושלושה מהם עצמם קבוצות.", hold=0.4),
], stage=IDEA,
   panel=st.card("c1", "rule", "🔑 קבוצה = <b>איברים בלבד</b>: בלי סדר ובלי חזרות")
         + st.card("c2", "plain", "איבר יכול להיות <b>קבוצה</b>"))

count = Scene("count", "סופרים איברים", [
    P("כדי לספור איברים מסתכלים רק על הרמה החיצונית. נקרא לקבוצה הזו $A$.", do=show("n-c1")),
    P("האיבר הראשון הוא המספר חמש.", do=show("a-n0")),
    P("השני הוא הקבוצה שבה רק שש. היא איבר אחד.", do=show("a-n1")),
    P("השלישי הוא הקבוצה חמש שש. גם היא איבר אחד, אף שיש בתוכה שני מספרים.", do=show("a-n2")),
    P("והרביעי הוא הקבוצה הריקה.", do=show("a-n3")),
    P("בסך הכול ארבעה איברים: $|A|=4$.", say="בסך הכול ארבעה איברים. הגודל של אֵיי הוא ארבע.", do=show("n-c2")),
    P("המלכודת: לספור גם מה שבתוך הקבוצות הפנימיות. שש, למשל, אינו איבר של $A$.", do=show("n-c3"), hold=0.4),
], stage='<div class="st-col" style="gap:30px">' + BAG_A + '<div class="st-big">$A$</div></div>',
   panel=st.card("n-c1", "plain", "$A=\\{5,\\{6\\},\\{5,6\\},\\varnothing\\}$")
         + st.card("n-c2", "rule", "🔑 $|A|=4$: כל איבר חיצוני נספר <b>פעם אחת</b>")
         + st.card("n-c3", "trap", "⚠️ קבוצה פנימית = איבר אחד, לא כמה"))

memb = Scene("memb", "שייכות מול הכלה", [
    P("עכשיו נבדיל בין שני סימנים. $x\\in A$ אומר ש-$x$ הוא איבר של $A$.", do=show("m-c1")),
    P("ואילו $B\\subseteq A$ אומר שכל איבר של $B$ הוא איבר של $A$. זו הכלה.", do=show("m-c2"),
      say="ואילו בִּי מוכלת באֵיי אומר שכל איבר של בִּי הוא איבר של אֵיי. זו הכלה."),
    P("חמש רשום ברמה החיצונית של $A$, ולכן $5\\in A$.", do=show("mc1"),
      say="חמש רשום ברמה החיצונית של אֵיי, ולכן חמש שייך לאֵיי."),
    P("אבל שש מופיע רק בתוך קבוצה פנימית, ולכן שש אינו איבר של $A$.", do=show("mc2"),
      say="אבל שש מופיע רק בתוך קבוצה פנימית, ולכן שש אינו איבר של אֵיי."),
    P("הקבוצה שבה רק שש כן רשומה ב-$A$, ולכן היא איבר.", do=show("mc3"),
      say="הקבוצה שבה רק שש כן רשומה ב-אֵיי, ולכן היא איבר."),
    P("אבל היא לא מוכלת ב-$A$: האיבר שלה, שש, לא נמצא ב-$A$.", do=show("mc4"),
      say="אבל היא לא מוכלת באֵיי: האיבר שלה, שש, לא נמצא באֵיי."),
    P("לעומת זאת הקבוצה שבה רק חמש כן מוכלת, כי חמש שייך ל-$A$, אף שהיא עצמה אינה איבר.", do=show("mc5"),
      say="לעומת זאת הקבוצה שבה רק חמש כן מוכלת באֵיי, כי חמש שייך לאֵיי, אף שהיא עצמה אינה איבר."),
    P("וגם הקבוצה שאיברה היחיד הוא הקבוצה שבה רק שש מוכלת, כי הקבוצה הזו היא איבר של $A$.", do=show("mc6"),
      say="וגם הקבוצה שאיברה היחיד הוא הקבוצה שבה רק שש מוכלת, כי הקבוצה הזו היא איבר של אֵיי.", hold=0.4),
], stage='<div class="st-col" style="width:100%;gap:12px">' + ROW({k: claims[k] for k in claims}) + '</div>',
   panel=st.card("m-c1", "rule", "🔑 $x\\in A$: $x$ הוא <b>איבר</b> של $A$")
         + st.card("m-c2", "rule", "🔑 $B\\subseteq A$: <b>כל איבר</b> של $B$ ב-$A$")
         + st.card("m-c3", "plain", "$\\{x\\}\\subseteq A\\iff x\\in A$"))
memb.panel = memb.panel.replace('id="m-c3" class="card plain h"', 'id="m-c3" class="card plain"')

empty = Scene("empty", "הקבוצה הריקה", [
    P("הקבוצה הריקה אין בה איברים בכלל, ולכן גודלה אפס.", do=show("p0")),
    P("אבל קבוצה שהאיבר היחיד בה הוא הקבוצה הריקה, כבר לא ריקה: יש בה איבר אחד.", do=show("p1", "y-n0")),
    P("לכן הריקה, והקבוצה שרשומה בה הריקה, הן שתי קבוצות שונות. זו מלכודת קלאסית.", do=show("e-c1")),
    P("הקבוצה הריקה מוכלת בכל קבוצה, כי אין בה אף איבר שיכול להכשיל את ההכלה.", do=show("q1", "e-c2"),
      say="הקבוצה הריקה מוכלת בכל קבוצה, כי אין בה אף איבר שיכול להכשיל את ההכלה."),
    P("אבל היא איבר של קבוצה רק אם היא רשומה בה במפורש. בקבוצה חמש שש היא לא רשומה.", do=show("q2", "e-c3"),
      say="אבל היא איבר של קבוצה רק אם היא רשומה בה במפורש. בקבוצה חמש שש היא לא רשומה.", hold=0.4),
], stage=EMP,
   panel=st.card("e-c1", "trap", "⚠️ $\\varnothing\\ne\\{\\varnothing\\}$: אפס איברים מול איבר אחד")
         + st.card("e-c2", "rule", "🔑 $\\varnothing\\subseteq A$ לכל קבוצה $A$")
         + st.card("e-c3", "rule", "🔑 $\\varnothing\\in A$ רק אם היא <b>רשומה</b> ב-$A$"))

eq = Scene("eq", "קבוצות שוות", [
    P("מתי שתי קבוצות שוות? כשיש בהן אותם איברים בדיוק, כלומר כל אחת מוכלת בשנייה.", do=show("q-c1")),
    P("ניקח $X$ עם שלושה ותשע, ו-$Y$ שבה תשע, שלוש וחזרה על תשע.", do=show("w1"),
      say="ניקח אִקְס עם שלוש ותשע, ו-וַואי שבה תשע, שלוש וחזרה על תשע. כל איבר של אִקְס נמצא בוַואי."),
    P("וגם כל איבר של $Y$ נמצא ב-$X$. שתי ההכלות מתקיימות, ולכן הקבוצות שוות.", do=show("w2", "w3"),
      say="וגם כל איבר של וַואי נמצא באִקְס. שתי ההכלות מתקיימות, ולכן הקבוצות שוות."),
    P("ועכשיו $Z$: שלוש, והקבוצה שבה רק תשע. התשע עצמו אינו איבר של $Z$, ולכן אין הכלה.", do=show("w4", "w5"),
      say="ועכשיו זֶד: שלוש, והקבוצה שבה רק תשע. התשע עצמו אינו איבר של זֶד, ולכן אין הכלה והן לא שוות."),
    P("תשע והקבוצה שבה רק תשע הם דברים שונים.", do=show("q-c2"), hold=0.4),
], stage=EQ,
   panel=st.card("q-c1", "rule", "🔑 $A=B\\iff A\\subseteq B$ וגם $B\\subseteq A$")
         + st.card("q-c2", "trap", "⚠️ $9\\ne\\{9\\}$: מספר אינו הקבוצה שמכילה אותו"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן. נתונה הקבוצה $A$, וצריך לקבוע אילו מהטענות נכונות.",
      say="שאלה בסגנון מבחן. נתונה הקבוצה אֵיי, וצריך לקבוע אילו מהטענות נכונות."),
    P("קודם נספור את הרמה החיצונית: המספר אחת, הקבוצה שני שלוש, והקבוצה שבה רק הקבוצה ארבע. שלושה איברים.",
      do=show("xq5"),
      say="קודם נספור את הרמה החיצונית: המספר אחת, הקבוצה שני שלוש, והקבוצה של ארבע בשתי שכבות סוגריים. שלושה איברים."),
    P("הקבוצה שני שלוש רשומה ברמה החיצונית, ולכן היא שייכת ל-$A$.", do=show("xq1"),
      say="הקבוצה שני שלוש רשומה ברמה החיצונית, ולכן היא שייכת לאֵיי."),
    P("אבל הכלה דורשת ששני וגם שלוש יהיו איברים של $A$. הם לא, ולכן אין הכלה.", do=show("xq2"),
      say="אבל הכלה דורשת ששתיים וגם שלוש יהיו איברים של אֵיי. הם לא, ולכן אין הכלה."),
    P(r"ל-$\{\{4\}\}$ יש איבר אחד, $\{4\}$. הוא לא רשום ב-$A$, ולכן אין הכלה.", do=show("xq3"),
      say="לקבוצה של ארבע בשתי שכבות סוגריים יש איבר אחד: ארבע בשכבה אחת. הוא לא רשום באֵיי, ולכן אין הכלה."),
    P(r"ל-$\{\{\{4\}\}\}$ יש איבר אחד, $\{\{4\}\}$, והוא כן רשום ב-$A$. לכן יש הכלה.", do=show("xq4"),
      say="לקבוצה של ארבע בשלוש שכבות סוגריים יש איבר אחד: ארבע בשתי שכבות. והוא כן רשום באֵיי. לכן יש הכלה."),
    P("המלכודת: כל שכבת סוגריים משנה את התשובה. קבוצה פנימית היא איבר אחד, ולא האיברים שבתוכה.", do=show("x-t"),
      hold=0.4),
], stage='<div class="st-col" style="width:100%;gap:12px">' + ROW({k: ex[k] for k in ["xq1", "xq2", "xq3", "xq4", "xq5"]}) + '</div>',
   panel=STEM + st.card("x-t", "trap", "⚠️ סוגריים נוספים = איבר אחר"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: קבוצה נקבעת לפי האיברים שלה בלבד, בלי סדר ובלי חזרות.", do=show("r-1")),
    P("איבר יכול להיות קבוצה, וקבוצה פנימית נספרת כאיבר אחד.", do=show("r-2")),
    P("שייכות היא לאיבר. הכלה דורשת שכל איבר ייכנס.", do=show("r-3")),
    P("והקבוצה הריקה מוכלת בכל קבוצה, אבל אינה אותו דבר כמו הקבוצה שרשומה בה הריקה. נתראה ברמה הבאה.",
      do=show("r-4"), hold=0.6),
], stage=r'<div class="st-col"><div class="st-big">$\{x\}\subseteq A\iff x\in A$</div></div>',
   panel=st.card("r-1", "rule", "🔑 קבוצה = האיברים שלה")
         + st.card("r-2", "rule", "🔑 קבוצה פנימית = איבר אחד")
         + st.card("r-3", "plain", "$\\in$: איבר &nbsp;|&nbsp; $\\subseteq$: כל האיברים")
         + st.card("r-4", "trap", "⚠️ $\\varnothing\\ne\\{\\varnothing\\}$"))

VIDEO = Video("S01", "sets", "שייכות, הכלה והקבוצה הריקה", [title, idea, count, memb, empty, eq, exam, recap], bank={})
