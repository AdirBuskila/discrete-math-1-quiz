# -*- coding: utf-8 -*-
"""N06 · פונקציית אוילר — video script (build: tools/video/vid.py N06).

Source: courses/number_theory/C06.js (lesson + goal). Exam part: 19S-A-Q5a (3 | n  =>  3*phi(n) = phi(3n)); no guided
quiz uses it and no quiz item twins it. The bank marks its solution official:false / confidence:med, so the proof is
re-checked here by assert (the bank's solution is right).
Not used on purpose: every quiz item of the course (C06: phi(13), phi(36), phi(100), phi(32)phi(9), phi(pq), 7^phi(10);
and the numbers of C01..C05, C07), the lesson examples (phi(10), phi(120), phi(4) vs phi(2)phi(2), 15), and the exam items
20A-A-Q1b (phi(5!) = phi(120), the lesson example) and 20A-A-Q2c (15 | n). No phi(36), phi(15), phi(10), phi(120) appears
(not even as a sanity check of the exam part: n = 30, 90 is used instead).
Worked examples (new): the coprime count for n = 14 on a grid; phi(54) from 54 = 2*3^3 (and the trap: a prime counted
once, however large its power); phi(35) = 4*6; the coprime trap phi(12) = 4 but phi(2)phi(6) = 2; Euler: 3^phi(20) mod 20,
and the trap 6^phi(9) = 0 mod 9 (gcd is 3). Every number is asserted.
"""
from math import gcd
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_number_theory as w


def phi(n):
    return int(sp.totient(n))


# ---------------------------------------------------------------- numbers (verified)
assert phi(14) == len([m for m in range(1, 15) if gcd(m, 14) == 1]) == 6
assert [m for m in range(1, 15) if gcd(m, 14) == 1] == [1, 3, 5, 9, 11, 13]
assert phi(7) == 6 and sp.isprime(7)
# phi(54)
assert sp.factorint(54) == {2: 1, 3: 3}
assert phi(54) == 18 and 54 // 2 == 27 and 27 * 2 // 3 == 18
assert phi(2) * phi(27) == 1 * 18 == 18 and 27 - 9 == 18
assert 27 * 2 // 3 * 2 // 3 == 12 and 12 != 18            # a prime counted twice would give 12
# phi(35)
assert phi(35) == 24 == 4 * 6 and 35 * 4 // 5 * 6 // 7 == 24 and phi(35) != 34
# the coprime trap
assert phi(12) == 4 and phi(2) * phi(6) == 2 and gcd(2, 6) == 2 and phi(2) * phi(6) != phi(12)
assert phi(3) * phi(4) == 2 * 2 == phi(12) and gcd(3, 4) == 1
# Euler
assert phi(20) == 8 and gcd(3, 20) == 1 and pow(3, 8, 20) == 1
assert 3**8 == 6561 == 328 * 20 + 1
assert phi(9) == 6 and gcd(6, 9) == 3 and pow(6, 6, 9) == 0 and pow(6, 6, 9) != 1
assert all(pow(m, phi(n), n) == 1 for n in range(2, 200) for m in range(1, n) if gcd(m, n) == 1)

# exam 19S-A-Q5a
Q = BANK["19S-A-Q5a"]
assert "3\\cdot\\varnothing(n)=\\varnothing(3n)" in Q["question"] and "3\\mid n" in Q["question"]
assert all(phi(3 * n) == 3 * phi(n) for n in range(3, 3000, 3))           # the claim, sampled (3 | n)
assert all(phi(3 * n) == 2 * phi(n) for n in range(1, 3000) if n % 3)     # the contrast: 3 does not divide n
for n in range(3, 1500, 3):                                                # the proof: n = 3^a * m
    a, m = 0, n
    while m % 3 == 0:
        m //= 3
        a += 1
    assert a >= 1 and gcd(3, m) == 1
    assert phi(n) == phi(3**a) * phi(m) == 2 * 3**(a - 1) * phi(m)
    assert phi(3 * n) == phi(3**(a + 1)) * phi(m) == 2 * 3**a * phi(m) == 3 * phi(n)
assert phi(30) == 8 and phi(90) == 24 == 3 * 8

# ---------------------------------------------------------------- figures
GRID = w.grid("g", 14, cols=7)

F54 = w.lines("f", [
    ("a", "פירוק", "54=2\\cdot3^{3}"),
    ("b", "נוסחה", "\\varphi(54)=54\\cdot\\frac12\\cdot\\frac23"),
    ("c", "חישוב", "=27\\cdot\\frac23=18"),
    ("d", "בדיקה", "\\varphi(2)\\cdot\\varphi(27)=1\\cdot(27-9)=18"),
])

F35 = w.lines("p", [
    ("a", "זרים", "\\gcd(5,7)=1"),
    ("b", "כפל", "\\varphi(35)=\\varphi(5)\\cdot\\varphi(7)=4\\cdot6=24"),
    ("c", "לא", "\\varphi(35)\\ne34"),
], cls="small")

TRAP = w.lines("t", [
    ("a", "", "\\varphi(12)=4"),
    ("b", "", "\\varphi(2)\\cdot\\varphi(6)=1\\cdot2=2"),
    ("c", "", "\\gcd(2,6)=2\\ne1"),
    ("d", "", "\\varphi(3)\\cdot\\varphi(4)=2\\cdot2=4\\quad(\\gcd=1)"),
], cls="small")

EU = w.lines("u", [
    ("a", "תנאי", "\\gcd(3,20)=1"),
    ("b", "אוילר", "\\varphi(20)=20\\cdot\\frac12\\cdot\\frac45=8"),
    ("c", "לכן", "3^{8}\\equiv1\\pmod{20}"),
    ("d", "בדיקה", "3^{8}=6561=328\\cdot20+1"),
], cls="small")

EU2 = w.lines("v", [
    ("a", "", "\\varphi(9)=6"),
    ("b", "", "\\gcd(6,9)=3\\ne1"),
    ("c", "", "6^{6}\\equiv0\\pmod9"),
], cls="small")

EXAM = w.lines("e", [
    ("a", "מפרקים", "n=3^{a}m,\\quad a\\ge1,\\ \\gcd(3,m)=1"),
    ("b", "עבור n", "\\varphi(n)=\\varphi(3^{a})\\varphi(m)=2\\cdot3^{a-1}\\varphi(m)"),
    ("c", "עבור 3n", "\\varphi(3n)=\\varphi(3^{a+1})\\varphi(m)=2\\cdot3^{a}\\varphi(m)"),
    ("d", "מסקנה", "\\varphi(3n)=3\\cdot\\varphi(n)"),
], cls="small")

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>'
        'אם <span class="nobr">$3\\mid n$</span>, הראו ש-<span class="nobr">$3\\varphi(n)=\\varphi(3n)$</span>.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את פונקציית אוילר."),
    P("נלמד לחשב אותה מפירוק לראשוניים, ולהשתמש בה במשפט אוילר."),
    P("ובסוף נוכיח טענה על פונקציית אוילר, מתוך מבחן.", hold=0.4),
], stage='<div class="kicker">N06 · תורת המספרים</div><h1>פונקציית אוילר</h1>'
         '<p>$\\varphi(n)$ ומשפט אוילר.</p>', layout="title")

idea = Scene("idea", "מה היא סופרת", [
    P("$\\varphi(n)$ סופרת כמה מספרים מאחת עד $n$ זרים ל-$n$, כלומר המחלק המשותף שלהם עם $n$ הוא אחת.",
      say="פִי של אֶן סופרת כמה מספרים, מאחת עד אֶן, זרים לאֶן. כלומר המחלק המשותף שלהם עם אֶן הוא אחת.",
      do=show("i-f")),
    P("ניקח ארבעה עשר. הוא שווה שתיים כפול שבע, ולכן כל מספר זוגי וכל כפולה של שבע לא זרים לו.",
      say="ניקח ארבעה עשר. הוא שווה שתיים כפול שבע, ולכן כל מספר זוגי, וכל כפולה של שבע, לא זרים לו."),
    P("נסמן את הזרים: אחת, שלוש, חמש, תשע, אחת עשרה, ושלוש עשרה.",
      do=show(*[f"g-ok-{m}" for m in (1, 3, 5, 9, 11, 13)])),
    P("שישה מספרים, ולכן $\\varphi(14)=6$.",
      say="שישה מספרים, ולכן פִי של ארבעה עשר שווה שש.", do=show("i-c1")),
    P("לראשוני $p$ כל המספרים הקטנים ממנו זרים לו, ולכן $\\varphi(p)=p-1$.",
      say="לראשוני פִּי, כל המספרים הקטנים ממנו זרים לו. ולכן פִי של פִּי שווה פִּי פחות אחת.",
      do=show("i-c2"), hold=0.4),
], stage=f'<div class="nt-stack">{GRID}<div class="nt-note">המסומנים: זרים ל-14</div></div>',
   panel=st.card("i-f", "rule", "🔑 $\\varphi(n)=\\#\\{1\\le m\\le n:\\gcd(m,n)=1\\}$")
         + st.card("i-c1", "ex", "$\\varphi(14)=6$")
         + st.card("i-c2", "plain", "$p$ ראשוני: $\\varphi(p)=p-1$"))

calc = Scene("calc", "חישוב מהפירוק", [
    P("ספירה ידנית לא מתאימה למספרים גדולים. במקום זה מפרקים לראשוניים. נחשב $\\varphi(54)$.",
      say="ספירה ידנית לא מתאימה למספרים גדולים. במקום זה מפרקים לראשוניים. נחשב פִי של חמישים וארבע."),
    P("חמישים וארבע שווה שתיים כפול שלוש בשלישית. הראשוניים השונים הם שתיים ושלוש.",
      do=show("f-a")),
    P("על כל ראשוני שונה מכפילים ב-$1-\\frac1p$. פעם אחת, גם אם החזקה גדולה.",
      say="על כל ראשוני שונה מכפילים באחד פחות אחד חלקי פִּי. פעם אחת, גם אם החזקה גדולה.",
      do=show("f-b", "c-t")),
    P("חמישים וארבע כפול חצי זה עשרים ושבע. ועשרים ושבע כפול שני שלישים זה שמונה עשרה.",
      do=show("f-c")),
    P("אפשר לבדוק בדרך אחרת: הפונקציה כפלית על מספרים זרים, ושתיים ועשרים ושבע זרים.",
      do=show("f-d")),
    P("עשרים ושבע הוא שלוש בשלישית, ולכן $\\varphi(27)=27-9=18$. יוצא אותו דבר.",
      say="עשרים ושבע הוא שלוש בשלישית, ולכן פִי של עשרים ושבע, הוא עשרים ושבע פחות תשע, כלומר שמונה עשרה. יוצא אותו דבר.",
      hold=0.4),
], stage=f'<div class="nt-stack">{F54}</div>',
   panel=st.card("c-t", "trap", "⚠️ כל ראשוני נספר פעם אחת: $(1-\\frac1p)$ בלבד, בלי קשר לחזקה"))

mult = Scene("mult", "מכפלה של זרים", [
    P("שני ראשוניים שונים: $\\varphi(35)$, כאשר שלושים וחמש שווה חמש כפול שבע.",
      say="שני ראשוניים שונים: פִי של שלושים וחמש, כאשר שלושים וחמש שווה חמש כפול שבע.",
      do=show("p-a")),
    P("חמש ושבע זרים, ולכן הפונקציה כפלית: ארבע כפול שש, עשרים וארבע.", do=show("p-b")),
    P("ושימו לב: זה לא שלושים וארבע. $n-1$ מתאים רק לראשוני.",
      say="ושימו לב: זה לא שלושים וארבע. אֶן פחות אחת מתאים רק לראשוני.", do=show("p-c", "m-t1")),
    P("עכשיו לתנאי. ניקח שתיים ושש: הם לא זרים, כי שתיים מחלק את שניהם.",
      do=show("t-a", "t-b", "t-c")),
    P("$\\varphi(2)\\cdot\\varphi(6)$ זה שתיים, אבל $\\varphi(12)$ זה ארבע. הכפליות נכשלה.",
      say="פִי של שתיים כפול פִי של שש, זה שתיים. אבל פִי של שתים עשרה זה ארבע. הכפליות נכשלה.",
      do=show("m-t2")),
    P("לעומת זאת שלוש וארבע זרים, ושם שתיים כפול שתיים נותן ארבע, כמו שצריך.",
      do=show("t-d"), hold=0.4),
], stage=f'<div class="nt-stack">{F35}{TRAP}</div>',
   panel=st.card("m-t1", "trap", "⚠️ $\\varphi(n)=n-1$ רק כש-$n$ ראשוני")
         + st.card("m-t2", "trap", "⚠️ $\\varphi(ab)=\\varphi(a)\\varphi(b)$ רק כש-$\\gcd(a,b)=1$"))

euler = Scene("euler", "משפט אוילר", [
    P("משפט אוילר: אם $m$ ו-$n$ זרים, אז $m^{\\varphi(n)}\\equiv1\\pmod n$. פרמה הוא המקרה שבו $n$ ראשוני.",
      say="משפט אוילר: אם אֶם ואֶן זרים, אז אֶם בחזקת פִי של אֶן, שקול לאחת מודולו אֶן. פרמה הוא המקרה שבו אֶן ראשוני.",
      do=show("u-r")),
    P("נחשב שלוש בחזקת $\\varphi(20)$, מודולו עשרים. קודם התנאי: שלוש ועשרים זרים.",
      say="נחשב שלוש בחזקת פִי של עשרים, מודולו עשרים. קודם התנאי: שלוש ועשרים זרים.",
      do=show("u-a")),
    P("עשרים הוא ארבע כפול חמש, ולכן $\\varphi(20)$ הוא עשרים כפול חצי כפול ארבע חמישיות: שמונה.",
      say="עשרים הוא ארבע כפול חמש, ולכן פִי של עשרים הוא עשרים כפול חצי, כפול ארבע חמישיות: שמונה.",
      do=show("u-b")),
    P("לפי אוילר, שלוש בחזקת שמונה שקול לאחת מודולו עשרים.", do=show("u-c")),
    P("בדיקה: שלוש בחזקת שמונה הוא 6561, וזה שלוש מאות עשרים ושמונה פעמים עשרים, ועוד אחת.",
      say="בדיקה: שלוש בחזקת שמונה הוא שישה אלפים חמש מאות שישים ואחת, וזה שלוש מאות עשרים ושמונה פעמים עשרים, ועוד אחת.",
      do=show("u-d")),
    P("והתנאי חשוב: שש ותשע לא זרים. $\\varphi(9)=6$, אבל שש בחזקת שש מתחלק בתשע, והשארית אפס.",
      say="והתנאי חשוב: שש ותשע לא זרים. פִי של תשע הוא שש, אבל שש בחזקת שש מתחלק בתשע, והשארית אפס.",
      do=show("v-a", "v-b", "v-c", "u-t"), hold=0.4),
], stage=f'<div class="nt-stack">{EU}{EU2}</div>',
   panel=st.card("u-r", "rule", "🔑 $\\gcd(m,n)=1\\ \\Rightarrow\\ m^{\\varphi(n)}\\equiv1\\pmod n$")
         + st.card("u-t", "trap", "⚠️ בלי $\\gcd(m,n)=1$ אין משפט"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: אם שלוש מחלק את $n$, הראו ש-$3\\varphi(n)=\\varphi(3n)$.",
      say="שאלה ממבחן: אם שלוש מחלק את אֶן, הראו ששלוש כפול פִי של אֶן, שווה פִי של שלוש אֶן."),
    P("הפיתוי: לכתוב $\\varphi(3n)=\\varphi(3)\\varphi(n)$. אבל שלוש ו-$n$ לא זרים, אז אי אפשר.",
      say="הפיתוי: לכתוב פִי של שלוש אֶן, שווה פִי של שלוש כפול פִי של אֶן. אבל שלוש ואֶן לא זרים, אז אי אפשר.",
      do=show("e-t")),
    P("במקום זה נפריד את כל השלשות: $n=3^a m$, כש-$a\\ge1$ ו-$m$ לא מתחלק בשלוש.",
      say="במקום זה נפריד את כל השלשות: אֶן שווה שלוש בחזקת אָלֶף, כפול אֶם, כש-אָלֶף לפחות אחת, ואֶם לא מתחלק בשלוש.",
      do=show("e-a")),
    P("שלוש בחזקת $a$ ו-$m$ זרים, ולכן $\\varphi(n)=2\\cdot3^{a-1}\\varphi(m)$.",
      say="שלוש בחזקת אָלֶף ואֶם זרים, ולכן פִי של אֶן שווה שתיים כפול שלוש בחזקת אָלֶף פחות אחת, כפול פִי של אֶם.",
      do=show("e-b")),
    P("עבור $3n$ החזקה עולה באחד: $\\varphi(3n)=2\\cdot3^{a}\\varphi(m)$.",
      say="עבור שלוש אֶן החזקה עולה באחד: פִי של שלוש אֶן שווה שתיים כפול שלוש בחזקת אָלֶף, כפול פִי של אֶם.",
      do=show("e-c")),
    P("ההבדל בין שתי השורות הוא רק גורם שלוש. לכן $\\varphi(3n)=3\\varphi(n)$.",
      say="ההבדל בין שתי השורות הוא רק גורם שלוש. לכן פִי של שלוש אֶן שווה שלוש כפול פִי של אֶן.",
      do=show("e-d", "e-ok"), hold=0.3),
    P("ואם שלוש לא מחלק את $n$, הם כן זרים, ושם $\\varphi(3n)=2\\varphi(n)$. בדיוק ההפך.",
      say="ואם שלוש לא מחלק את אֶן, הם כן זרים, ושם פִי של שלוש אֶן שווה שתיים כפול פִי של אֶן. בדיוק ההפך."),
    P("בדיקה על מספר: שלושים מתחלק בשלוש. $\\varphi(30)=8$, ו-$\\varphi(90)=24$, שלוש פעמים שמונה.",
      say="בדיקה על מספר: שלושים מתחלק בשלוש. פִי של שלושים הוא שמונה, ופִי של תשעים הוא עשרים וארבע, שלוש פעמים שמונה.",
      do=show("e-n"), hold=0.5),
], stage=f'<div class="nt-stack">{EXAM}</div>',
   panel=STEM
         + st.card("e-t", "trap", "⚠️ $\\gcd(3,n)=3$: אי אפשר $\\varphi(3)\\varphi(n)$")
         + st.card("e-ok", "ex", "<b>מסקנה</b>: $\\varphi(3n)=3\\varphi(n)$")
         + st.card("e-n", "plain", "$\\varphi(30)=8,\\ \\varphi(90)=24=3\\cdot8$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: $\\varphi(n)$ סופרת את הזרים ל-$n$. מפרקים לראשוניים ומכפילים ב-$1-\\frac1p$ לכל ראשוני שונה.",
      say="לסיכום: פִי של אֶן סופרת את הזרים לאֶן. מפרקים לראשוניים, ומכפילים באחד פחות אחד חלקי פִּי, לכל ראשוני שונה.",
      do=show("r-1")),
    P("היא כפלית רק על זרים, ו-$n-1$ רק לראשוני.",
      say="היא כפלית רק על זרים, ואֶן פחות אחת, רק לראשוני.", do=show("r-2")),
    P("ומשפט אוילר: אם $m$ ו-$n$ זרים, אז $m^{\\varphi(n)}\\equiv1$ מודולו $n$.",
      say="ומשפט אוילר: אם אֶם ואֶן זרים, אז אֶם בחזקת פִי של אֶן שקול לאחת, מודולו אֶן.", do=show("r-3")),
    P("בשלב הבא נחבר את פרמה ווילסון לשאלות gcd. נתראה.", hold=0.6,
      say="בשלב הבא נחבר את פרמה ווילסון לשאלות על המחלק המשותף המקסימלי. נתראה."),
], stage=f'<div class="nt-stack">{w.grid("g2", 14, cols=7)}</div>',
   panel=st.card("r-1", "rule", "🔑 $\\varphi(n)=n\\prod_{p\\mid n}\\left(1-\\frac1p\\right)$")
         + st.card("r-2", "trap", "⚠️ כפלית רק על זרים; $\\varphi(n)=n-1$ רק לראשוני")
         + st.card("r-3", "rule", "🔑 $\\gcd(m,n)=1\\Rightarrow m^{\\varphi(n)}\\equiv1\\pmod n$"))

VIDEO = Video("N06", "number_theory", "פונקציית אוילר", [title, idea, calc, mult, euler, exam, recap],
              bank={"19S-A-Q5a": None})
