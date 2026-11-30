# -*- coding: utf-8 -*-
"""S04 · קבוצת חזקה — video script (build: tools/video/vid.py S04).

Source: courses/sets/C04.js (lesson + goal). Exam anchor: 19A-B-Q1b (define the Cartesian product, then count
{{{{∅}}},P({{{1}},∅}),{{∅}}} x {1,P({1,2})}: 3*2 = 6, where P(...) counts as ONE element), an open question not used by
any guided quiz (bank={"19A-B-Q1b": None}); the bank solution is correct (asserted below on frozensets).
Not used on purpose: every C04 quiz item (P(P({1,2})), A={1,{2}}, the 4-element chain of ∅, P({∅})) and the boss items,
the lesson examples (P(∅), P({∅}), P({a,b})) and the number 16 (answer of Q1/Q3).
Worked examples (new): P({1,2,3}) by size (8 = 1+3+3+1); the in/out table; B={7,{7},{8,9}} with five claims about P(B).
Every set, count and claim is computed on frozensets.
"""
import itertools
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_sets as w

E = frozenset
EMPTY = E()
pw = lambda S: E(w.powerset(S))

# ---------------------------------------------------------------- numbers (verified)
S3 = E({1, 2, 3})
PS = w.powerset(S3)
assert len(PS) == 8 and [sum(1 for s in PS if len(s) == k) for k in range(4)] == [1, 3, 3, 1]
assert EMPTY in PS and S3 in PS and all(isinstance(s, frozenset) for s in PS)
assert len(pw(EMPTY)) == 1 and EMPTY in pw(EMPTY)
assert all(len(pw(E(range(n)))) == 2 ** n for n in range(8))
# B = {7, {7}, {8,9}}
B = E({7, E({7}), E({8, 9})})
assert len(B) == 3 and len(pw(B)) == 8
claims = [("pc1", "$\\{7\\}\\in P(B)$", E({7}) in pw(B)), ("pc2", "$\\{\\{7\\}\\}\\in P(B)$", E({E({7})}) in pw(B)),
          ("pc3", "$\\{8,9\\}\\in P(B)$", E({8, 9}) in pw(B)), ("pc4", "$\\{\\{8,9\\}\\}\\in P(B)$", E({E({8, 9})}) in pw(B)),
          ("pc5", "$7\\in P(B)$", 7 in pw(B))]
assert [c[2] for c in claims] == [True, True, False, True, False]
assert E({8, 9}) in B and not (E({8, 9}) <= B) and (E({7}) in B) and (E({7}) <= B)

# exam 19A-B-Q1b
Q = BANK["19A-B-Q1b"]
assert "מכפלה קרטזית" in Q["question"] and Q["question"].count("P(") >= 2 and "6" in Q["solution"]
e1 = E({E({E({EMPTY})})})            # {{{∅}}}
T0 = E({E({E({1})}), EMPTY})          # {{{1}},∅}
e2 = pw(T0)
e3 = E({E({EMPTY})})                  # {{∅}}
X = E({e1, e2, e3})
Y = E({1, pw(E({1, 2}))})
assert len(e1) == 1 and len(T0) == 2 and len(e2) == 4 and e1 != e3
assert len(X) == 3 and len(Y) == 2
prod = set(itertools.product(X, Y))
assert len(prod) == 6 == len(X) * len(Y)
assert len(e2) == 4 and len(X) != 3 + len(e2) - 1          # the trap: counting inside P(...)


# ---------------------------------------------------------------- figures
SUBS = w.subsets("s", ["1", "2", "3"])
CH = w.choices("c", ["1", "2", "3"])
BB = w.bag("nb", ["$7$", ["$7$"], ["$8$", "$9$"]])
CL = '<div class="st-col" style="width:100%;gap:10px">' + "".join(
    w.verdict_row(i, t, v) for i, t, v in claims) + '</div>'
XB = w.bag("xb", ["$\\{\\{\\{\\varnothing\\}\\}\\}$", "$P(\\{\\{\\{1\\}\\},\\varnothing\\})$", "$\\{\\{\\varnothing\\}\\}$"], cls="sm")
YB = w.bag("yb", ["$1$", "$P(\\{1,2\\})$"], cls="sm")
GR = w.pairs("g", ["a", "b", "c"], ["1", "p"])
EXS = ('<div class="st-col" style="gap:8px;width:100%"><div class="st-row"><span class="st-cap2">$X=$</span>' + XB + '</div>'
       '<div class="st-row"><span class="st-cap2">$Y=$</span>' + YB + '</div>'
       '<div id="gw" class="h st-col">' + GR + '</div></div>')
STEM = ('<div class="qstem"><span class="qid">19A-B-Q1b</span>הגדירו <b>מכפלה קרטזית</b>, וחשבו כמה איברים יש בקבוצה '
        '<span class="nobr">$X\\times Y$</span> (ראו בציור).</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את קבוצת החזקה: מהי, איך רושמים אותה, וכמה איברים יש בה."),
    P("נראה מה קורה כשאיברי הקבוצה הם עצמם קבוצות, ואיפה כאן הטעויות הנפוצות."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">S04 · קבוצות וקבוצת חזקה</div><h1>קבוצת החזקה</h1>'
         '<p>קבוצה שאיבריה הם כל תתי-הקבוצות, וכמה יש מהן.</p>', layout="title")

defn = Scene("defn", "מהי קבוצת חזקה", [
    P("קבוצת החזקה של $A$ היא קבוצה שאיבריה הם כל תתי-הקבוצות של $A$.",
      say="קבוצת החזקה של אֵיי היא קבוצה שאיבריה הם כל תתי-הקבוצות של אֵיי.", do=show("d-c1")),
    P("נבנה אותה עבור הקבוצה אחת, שתיים, שלוש. נתחיל בתת-הקבוצה בלי איברים: הקבוצה הריקה.",
      do=show("s-g0")),
    P("אחר כך שלוש תתי-קבוצות עם איבר אחד, אחת לכל איבר.", do=show("s-g1")),
    P("ושלוש עם שני איברים: אחת ושתיים, אחת ושלוש, ושתיים ושלוש.", do=show("s-g2")),
    P("ולבסוף תת-הקבוצה עם שלושה איברים: הקבוצה כולה.", do=show("s-g3")),
    P("בסך הכול שמונה איברים. וכל איבר של קבוצת החזקה הוא בעצמו קבוצה.", do=show("d-c2")),
    P("לכן $X\\in P(A)$ אם ורק אם $X\\subseteq A$. זו ההגדרה, וזה כל מה שצריך.", do=show("d-c3"),
      say="לכן איקס שייך לקבוצת החזקה של אֵיי, אם ורק אם איקס מוכלת באֵיי. זו ההגדרה, וזה כל מה שצריך.", hold=0.4),
], stage='<div class="st-col">' + SUBS + '</div>',
   panel=st.card("d-c1", "plain", "$A=\\{1,2,3\\}$")
         + st.card("d-c3", "rule", "🔑 $X\\in P(A)\\iff X\\subseteq A$")
         + st.card("d-c2", "rule", "🔑 תמיד $\\varnothing\\in P(A)$ וגם $A\\in P(A)$"))

count = Scene("count", "כמה איברים", [
    P("למה שמונה? תת-קבוצה בונים בהחלטה על כל איבר: בפנים, או בחוץ.", do=show("n-c1")),
    P("שורה אחת בטבלה היא תת-קבוצה אחת. בשורה הראשונה כולם בחוץ: זו הקבוצה הריקה.", do=show("c-r0")),
    P("וממשיכים: בכל שורה בוחרים אחרת, בלי לחזור על אותה בחירה פעמיים.", do=show("c-r1", "c-r2", "c-r3", "c-r4", "c-r5", "c-r6")),
    P("עד השורה האחרונה, שבה כולם בפנים: הקבוצה כולה.", do=show("c-r7")),
    P("לאיבר הראשון שתי אפשרויות, לשני שתיים, ולשלישי שתיים. שתיים כפול שתיים כפול שתיים.",
      do=show("n-c2")),
    P("לקבוצה עם $n$ איברים יש $2^n$ תתי-קבוצות, ולכן $|P(A)|=2^n$.",
      say="לקבוצה עם אֶן איברים יש שתיים בחזקת אֶן תתי-קבוצות, ולכן הגודל של קבוצת החזקה הוא שתיים בחזקת אֶן.",
      do=show("n-c3")),
    P("וגם לקבוצה הריקה: אין החלטות, יש דרך אחת. קבוצת החזקה שלה אינה ריקה, יש בה איבר אחד.",
      do=show("n-c4"), hold=0.4),
], stage='<div class="st-col">' + CH + '</div>',
   panel=st.card("n-c1", "plain", "לכל איבר: <b>בפנים</b> או <b>בחוץ</b>")
         + st.card("n-c2", "plain", "$2\\cdot2\\cdot2=8$")
         + st.card("n-c3", "rule", "🔑 $|A|=n\\Rightarrow|P(A)|=2^n$")
         + st.card("n-c4", "trap", "⚠️ $P(\\varnothing)=\\{\\varnothing\\}$: איבר אחד, לא אפס"))

nested = Scene("nested", "איברים שהם קבוצות", [
    P("כשאיברי הקבוצה הם קבוצות, קודם סופרים כמה איברים שונים יש ברמה החיצונית. הנה $B$.",
      say="כשאיברי הקבוצה הם קבוצות, קודם סופרים כמה איברים שונים יש ברמה החיצונית. הנה בִּי."),
    P("המספר שבע, הקבוצה שבה רק שבע, והקבוצה שמונה תשע. שלושה איברים.", do=show("nb-n0", "nb-n1", "nb-n2")),
    P("לכן בקבוצת החזקה שמונה איברים: שתיים בחזקת שלוש. אין צורך לספור את שמונה ותשע בנפרד.", do=show("m-c1")),
    P("עכשיו נבדוק שייכות. האם הקבוצה שבה רק שבע שייכת לקבוצת החזקה? כן: שבע הוא איבר של $B$, ולכן היא מוכלת.",
      do=show("pc1"), say="עכשיו נבדוק שייכות. האם הקבוצה שבה רק שבע שייכת לקבוצת החזקה של בִּי? כן: שבע הוא איבר של בִּי, ולכן היא מוכלת."),
    P("וגם הקבוצה שאיברה היחיד הוא הקבוצה שבה רק שבע: כי הקבוצה שבה רק שבע היא איבר של $B$.", do=show("pc2"),
      say="וגם הקבוצה שאיברה היחיד הוא הקבוצה שבה רק שבע: כי הקבוצה שבה רק שבע היא איבר של בִּי."),
    P("אבל הקבוצה שמונה תשע לא שייכת: שמונה אינו איבר של $B$, ולכן היא אינה מוכלת.", do=show("pc3"),
      say="אבל הקבוצה שמונה תשע לא שייכת: שמונה אינו איבר של בִּי, ולכן היא אינה מוכלת בבִּי."),
    P("ואילו הקבוצה שאיברה היחיד הוא שמונה תשע כן שייכת: שמונה תשע הוא איבר של $B$.", do=show("pc4"),
      say="ואילו הקבוצה שאיברה היחיד הוא הקבוצה שמונה תשע כן שייכת: שמונה תשע הוא איבר של בִּי."),
    P("והמספר שבע עצמו לא שייך. איברי קבוצת החזקה הם קבוצות, ושבע אינו תת-קבוצה של $B$.", do=show("pc5", "m-c2"),
      say="והמספר שבע עצמו לא שייך. איברי קבוצת החזקה הם קבוצות, ושבע אינו תת-קבוצה של בִּי.", hold=0.4),
], stage='<div class="st-col" style="width:100%;gap:16px">' + BB + CL + '</div>',
   panel=st.card("m-c1", "rule", "🔑 סופרים איברים שונים ברמה החיצונית, ואז $2^n$")
         + st.card("m-c2", "trap", "⚠️ $a\\in A$ לא אומר $a\\in P(A)$; נכון: $\\{a\\}\\in P(A)$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: להגדיר מכפלה קרטזית, ולחשב כמה איברים יש בקבוצה $X\\times Y$.",
      say="שאלה ממבחן: להגדיר מכפלה קרטזית, ולחשב כמה איברים יש בקבוצה איקס כפול וַואי."),
    P("ההגדרה: המכפלה הקרטזית של שתי קבוצות היא קבוצת כל הזוגות הסדורים, הראשון מהקבוצה הראשונה והשני מהשנייה.",
      do=show("e-d")),
    P("לכן הגודל הוא מכפלת הגדלים. נספור את $X$ ואת $Y$ בנפרד, ורק ברמה החיצונית.",
      say="לכן הגודל הוא מכפלת הגדלים. נספור את איקס ואת וַואי בנפרד, ורק ברמה החיצונית."),
    P("האיבר הראשון של $X$ הוא הקבוצה הריקה, עטופה בשלוש שכבות סוגריים.", do=show("xb-n0"),
      say="האיבר הראשון של איקס הוא הקבוצה הריקה, עטופה בשלוש שכבות סוגריים."),
    P("השני הוא קבוצת החזקה של קבוצה עם שני איברים. יש בה ארבעה איברים, אבל בתוך $X$ היא איבר אחד.", do=show("xb-n1", "e-t"),
      say="השני הוא קבוצת החזקה של קבוצה עם שני איברים. יש בה ארבעה איברים, אבל בתוך איקס היא איבר אחד."),
    P("והשלישי הוא הקבוצה הריקה בשתי שכבות. אלה שלוש קבוצות שונות, כי מספר השכבות שונה. אז $|X|=3$.", do=show("xb-n2"),
      say="והשלישי הוא הקבוצה הריקה בשתי שכבות. אלה שלוש קבוצות שונות, כי מספר השכבות שונה. לכן בקבוצה איקס שלושה איברים."),
    P("ב-$Y$ יש את המספר אחת ואת קבוצת החזקה של אחת שתיים. אחת אינו קבוצה כזו, ולכן שני איברים.", do=show("yb-n0", "yb-n1"),
      say="בוַואי יש את המספר אחת ואת קבוצת החזקה של אחת שתיים. אחת אינו קבוצה כזו, ולכן שני איברים."),
    P("כל איבר של $X$ מתחבר לכל איבר של $Y$: שלוש שורות, שתי עמודות.", do=show("gw", "g-c0-0", "g-c0-1", "g-c1-0", "g-c1-1", "g-c2-0", "g-c2-1"),
      say="כל איבר של איקס מתחבר לכל איבר של וַואי: שלוש שורות, שתי עמודות."),
    P("ולכן בסך הכול $3\\cdot2=6$ איברים.", do=show("e-ok"), say="ולכן בסך הכול שלוש כפול שתיים, כלומר שישה איברים.", hold=0.4),
], stage=EXS,
   panel=STEM + st.card("e-d", "rule", "🔑 $A\\times B=\\{(a,b)\\mid a\\in A,\\ b\\in B\\}$")
         + st.card("e-t", "trap", "⚠️ $P(\\dots)$ בתוך הקבוצה = איבר <b>אחד</b>")
         + st.card("e-ok", "ex", "$|X\\times Y|=3\\cdot2=6$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: קבוצת החזקה היא קבוצת כל תתי-הקבוצות, והשייכות אליה היא הכלה.", do=show("r-1")),
    P("לקבוצה עם $n$ איברים יש $2^n$ תתי-קבוצות, כולל הריקה והקבוצה כולה.",
      say="לקבוצה עם אֶן איברים יש שתיים בחזקת אֶן תתי-קבוצות, כולל הריקה והקבוצה כולה.", do=show("r-2")),
    P("כשהאיברים הם קבוצות, סופרים רק את הרמה החיצונית.", do=show("r-3")),
    P("וקבוצת החזקה של הריקה אינה ריקה. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="st-col"><div class="st-big">$|P(A)|=2^{|A|}$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $X\\in P(A)\\iff X\\subseteq A$")
         + st.card("r-2", "rule", "🔑 $|P(A)|=2^n$")
         + st.card("r-3", "plain", "קבוצה פנימית = איבר אחד")
         + st.card("r-4", "trap", "⚠️ $P(\\varnothing)\\ne\\varnothing$"))

VIDEO = Video("S04", "sets", "קבוצת החזקה", [title, defn, count, nested, exam, recap], bank={"19A-B-Q1b": None})
