# -*- coding: utf-8 -*-
"""N02 · משפט פרמה הקטן — video script (build: tools/video/vid.py N02).

Source: courses/number_theory/C02.js (lesson + goal). Exam part: 18B-A-Q4d, only its first step (n = gcd(11, 70^10 - 1)
= 11 by Fermat); the rest of that question (phi of phi) belongs to level 6 and is not solved here. No guided quiz uses
18B-A-Q4d. Not used on purpose: every quiz item of the course (C02: 5^12 mod 13, 4^30 mod 31, m = 22 for p = 11,
22^10 mod 11, 7 | 2^12 - 1; and the numbers of C01, C03..C07), the lesson examples (3^6 mod 7, 2^10 mod 11, 2^12 mod 7),
and 18A-A-Q3a (it needs phi(p) = p - 1, which would answer the C06 quiz item phi(13)).
Worked examples (new): the powers of 2 and 3 mod 5 (both reach 1 at k = 4 = p - 1); 3^16 mod 17 and 3^48 = (3^16)^3;
the two traps: 17^16 = 0 mod 17 (p | m) and 2^8 = 4 mod 9 (9 is not prime). Every number is asserted.
"""
from math import gcd
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_number_theory as w

# ---------------------------------------------------------------- numbers (verified)
assert [pow(2, k, 5) for k in range(1, 5)] == [2, 4, 3, 1]
assert [pow(3, k, 5) for k in range(1, 5)] == [3, 4, 2, 1]
assert all(pow(m, 4, 5) == 1 for m in range(1, 5))
assert all(pow(m, p - 1, p) == 1 for p in sp.primerange(2, 200) for m in range(1, 3 * p) if m % p)   # the theorem, sampled

# example: 3^16 mod 17, and a power of the Fermat power
assert sp.isprime(17) and 3 % 17 != 0 and pow(3, 16, 17) == 1
assert 3**16 == 43046721 and 43046721 == 2532160 * 17 + 1
assert 48 == 3 * 16 and pow(3, 48, 17) == 1 and (3**48 - 1) % 17 == 0
# traps
assert 17**16 % 17 == 0                                     # p | m: the power is 0, not 1
assert not sp.isprime(9) and pow(2, 8, 9) == 4 and 2**8 == 256 == 28 * 9 + 4

# exam 18B-A-Q4d (first step): n = gcd(11, 70^10 - 1)
Q = BANK["18B-A-Q4d"]
assert "70^{10}-1" in Q["question"] and "n=11" in Q["solution"]
assert sp.isprime(11) and 70 == 6 * 11 + 4 and 70 % 11 == 4
assert pow(70, 10, 11) == 1 and (70**10 - 1) % 11 == 0
assert gcd(11, 70**10 - 1) == 11
assert sp.divisors(11) == [1, 11]                           # gcd(11, X) divides 11: it is 1 or 11

# ---------------------------------------------------------------- figures
T2 = w.powers("t2", 2, 5, 4)
T3 = w.powers("t3", 3, 5, 4)

EX = w.lines("x", [
    ("a", "תנאים", "$17$ ראשוני, וגם $17\\nmid3$"),
    ("b", "פרמה", "3^{16}=3^{17-1}\\equiv1\\pmod{17}"),
    ("c", "בדיקה", "3^{16}=43046721=2532160\\cdot17+1"),
    ("d", "חזקה", "3^{48}=\\left(3^{16}\\right)^3\\equiv1^3=1"),
])

EXAM = w.lines("e", [
    ("a", "תנאים", "$11$ ראשוני, $70=6\\cdot11+4$, ולכן $11\\nmid70$"),
    ("b", "פרמה", "70^{10}=70^{11-1}\\equiv1\\ \\Rightarrow\\ 11\\mid70^{10}-1"),
    ("c", "gcd", "\\gcd(11,\\,X)\\mid11\\ \\Rightarrow\\ \\gcd\\in\\{1,11\\}"),
    ("d", "", "11\\mid11,\\ \\ 11\\mid70^{10}-1\\ \\Rightarrow\\ n=11"),
], cls="small")

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>(הצעד הראשון של השאלה) '
        'מצאו את <span class="nobr">$n=\\gcd\\left(11,\\ 70^{10}-1\\right)$</span>.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את משפט פרמה הקטן."),
    P("נבין מתי מותר להפעיל אותו, מה הוא נותן, ומה קורה כשאחד התנאים לא מתקיים."),
    P("ובסוף נפתור צעד מתוך שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">N02 · תורת המספרים</div><h1>משפט פרמה הקטן</h1>'
         '<p>מתי מותר להפעיל אותו, ומה מתקבל.</p>', layout="title")

idea = Scene("idea", "המשפט", [
    P("נסתכל על החזקות של שתיים מודולו חמש: שתיים, ארבע, שלוש, ואז אחת.", do=show(*[f"t2-v-{k}" for k in range(1, 5)], "t2-one-4")),
    P("ועל החזקות של שלוש: שלוש, ארבע, שתיים, ושוב אחת, באותו מקום.", do=show(*[f"t3-v-{k}" for k in range(1, 5)], "t3-one-4")),
    P("שתיהן מגיעות לאחת בחזקה הרביעית. ארבע זה בדיוק חמש פחות אחת.", do=show("t2-hi-4", "t3-hi-4")),
    P("זה לא מקרי. זה משפט פרמה הקטן: אם $p$ ראשוני ו-$p$ לא מחלק את $m$, אז $m^{p-1}\\equiv1\\pmod p$.",
      do=show("i-f"),
      say="זה לא מקרי. זה משפט פרמה הקטן: אם פִּי ראשוני, ופִּי לא מחלק את אֶם, אז אֶם בחזקת פִּי פחות אחת "
          "שקול לאחת, מודולו פִּי."),
    P("ובניסוח של התחלקות: $p$ מחלק את $m^{p-1}-1$.", do=show("i-g"),
      say="ובניסוח של התחלקות: פִּי מחלק את אֶם בחזקת פִּי פחות אחת, פחות אחת."),
    P("יש כאן שני תנאים, ושניהם חשובים: $p$ **ראשוני**, ו-$m$ **לא מתחלק** ב-$p$.", do=show("i-c"),
      say="יש כאן שני תנאים, ושניהם חשובים: פִּי ראשוני, ואֶם לא מתחלק בפִּי.", hold=0.4),
], stage=f'<div class="nt-stack">{T2}{T3}</div>',
   panel=st.card("i-f", "rule", "🔑 $p$ ראשוני, $p\\nmid m\\ \\Rightarrow\\ m^{p-1}\\equiv1\\pmod p$")
         + st.card("i-g", "plain", "כלומר $p\\mid m^{p-1}-1$")
         + st.card("i-c", "trap", "⚠️ שני תנאים: $p$ ראשוני, וגם $p\\nmid m$"))

ex = Scene("ex", "מפעילים את המשפט", [
    P("דוגמה: מהי השארית של $3^{16}$ בחלוקה בשבע עשרה?", do=show("x-q"),
      say="דוגמה: מהי השארית של שלוש בחזקת שש עשרה, בחלוקה בשבע עשרה?"),
    P("קודם התנאים: שבע עשרה ראשוני, והוא לא מחלק את שלוש.", do=show("x-a")),
    P("והמעריך, שש עשרה, הוא בדיוק שבע עשרה פחות אחת. אז לפי פרמה, השארית היא אחת.", do=show("x-b")),
    P("אפשר לבדוק: $3^{16}$ הוא מספר בן שמונה ספרות, ובאמת נשארת ממנו אחת.", do=show("x-c"),
      say="אפשר לבדוק: שלוש בחזקת שש עשרה הוא מספר בן שמונה ספרות, ובאמת נשארת ממנו אחת."),
    P("ומה עם $3^{48}$? פרמה נותן רק את המעריך שש עשרה, אז כותבים חזקה של חזקה.", do=show("x-d"),
      say="ומה עם שלוש בחזקת ארבעים ושמונה? פרמה נותן רק את המעריך שש עשרה, אז כותבים חזקה של חזקה."),
    P("ארבעים ושמונה זה שלוש פעמים שש עשרה. ואחת בשלישית היא אחת.", do=show("x-r"), hold=0.4),
], stage='<div class="nt-stack">'
         '<div id="x-q" class="nt-big h">$3^{16}\\bmod 17$</div>'
         f'{EX}</div>',
   panel=st.card("x-r", "rule", "🔑 מעריך שהוא כפולה של $p-1$: כותבים $m^{k(p-1)}=\\left(m^{p-1}\\right)^k\\equiv1$"))

traps = Scene("traps", "כשתנאי חסר", [
    P("עכשיו נשבור את התנאים, אחד אחד. ראשון: $17^{16}$ מודולו שבע עשרה.", do=show("t-a"),
      say="עכשיו נשבור את התנאים, אחד אחד. ראשון: שבע עשרה בחזקת שש עשרה, מודולו שבע עשרה."),
    P("המעריך מתאים, אבל שבע עשרה מחלק את הבסיס. הבסיס שקול לאפס, ולכן כל החזקה שקולה לאפס, לא לאחת.",
      do=show("t-a2", "t-c1")),
    P("שני: מודולו תשע, שאינו ראשוני. אם היינו מפעילים בטעות, היינו מצפים ש-$2^8$ ייתן אחת.", do=show("t-b"),
      say="שני: מודולו תשע, שאינו ראשוני. אם היינו מפעילים בטעות, היינו מצפים ששתיים בחזקת שמונה ייתן אחת."),
    P("אבל מאתיים חמישים ושש זה עשרים ושמונה פעמים תשע, ועוד ארבע. השארית היא ארבע.", do=show("t-b2", "t-c2")),
    P("אז לפני כל שימוש בפרמה כותבים במפורש: $p$ ראשוני, ו-$p$ לא מחלק את הבסיס.", do=show("t-r"),
      say="אז לפני כל שימוש בפרמה כותבים במפורש: פִּי ראשוני, ופִּי לא מחלק את הבסיס.", hold=0.4),
], stage='<div class="nt-stack">'
         '<div id="t-a" class="nt-big h">$17^{16}\\bmod 17$</div>'
         '<div id="t-a2" class="nt-big h">$17\\equiv0\\ \\Rightarrow\\ 17^{16}\\equiv0^{16}=0$</div>'
         '<div id="t-b" class="nt-big h">$2^{8}\\bmod 9$</div>'
         '<div id="t-b2" class="nt-big h">$2^8=256=28\\cdot9+4\\equiv4\\ne1$</div></div>',
   panel=st.card("t-c1", "trap", "⚠️ $p\\mid m$: אז $m^{p-1}\\equiv0$, לא $1$")
         + st.card("t-c2", "trap", "⚠️ $9$ אינו ראשוני: המשפט לא חל")
         + st.card("t-r", "rule", "🔑 תמיד כותבים: $p$ ראשוני, $p\\nmid m$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן. הצעד הראשון שלה: מצאו את $n$, המחלק המשותף המקסימלי של אחת עשרה ושל $70^{10}-1$.",
      say="שאלה ממבחן. הצעד הראשון שלה: מצאו את אֶן, המחלק המשותף המקסימלי של אחת עשרה, ושל שבעים בחזקת עשר, פחות אחת."),
    P("המספר השני ענק. אבל המעריך עשר הוא אחת עשרה פחות אחת, וזה רמז לפרמה.", do=show("e-hint")),
    P("התנאים: אחת עשרה ראשוני. ושבעים זה שש פעמים אחת עשרה ועוד ארבע, אז אחת עשרה לא מחלק אותו.", do=show("e-a")),
    P("לכן לפי פרמה, $70^{10}$ שקול לאחת, כלומר אחת עשרה מחלק את $70^{10}-1$.", do=show("e-b"),
      say="לכן לפי פרמה, שבעים בחזקת עשר שקול לאחת, כלומר אחת עשרה מחלק את שבעים בחזקת עשר פחות אחת."),
    P("ועכשיו ה-gcd: הוא מחלק את אחת עשרה, ולאחת עשרה יש רק שני מחלקים, אחת ואחת עשרה.", do=show("e-c"),
      say="ועכשיו המחלק המשותף המקסימלי: הוא מחלק את אחת עשרה, ולאחת עשרה יש רק שני מחלקים, אחת ואחת עשרה."),
    P("אחת עשרה מחלק את שני המספרים, אז הוא המחלק המשותף הגדול ביותר: $n=11$.", do=show("e-d", "e-ok"),
      say="אחת עשרה מחלק את שני המספרים, אז הוא המחלק המשותף הגדול ביותר: אֶן שווה אחת עשרה.", hold=0.3),
    P("המלכודת: לכתוב ״לפי פרמה״ בלי לבדוק שאחת עשרה לא מחלק את שבעים. בלי הבדיקה, אין הוכחה.", do=show("e-t")),
    P("ואת המשך השאלה, עם פונקציית אוילר, נפגוש בשלב שש.", hold=0.5),
], stage=f'<div class="nt-stack">{EXAM}</div>',
   panel=STEM
         + st.card("e-hint", "plain", "רמז: $10=11-1$")
         + st.card("e-ok", "ex", "<b>התשובה</b>: $n=11$")
         + st.card("e-t", "trap", "⚠️ בלי $11\\nmid70$, פרמה לא חל"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: אם $p$ ראשוני ולא מחלק את $m$, אז $m^{p-1}$ שקול לאחת מודולו $p$.", do=show("r-1"),
      say="לסיכום: אם פִּי ראשוני ולא מחלק את אֶם, אז אֶם בחזקת פִּי פחות אחת, שקול לאחת מודולו פִּי."),
    P("מעריך שהוא כפולה של $p-1$ כותבים כחזקה של החזקה הזאת.", do=show("r-2"),
      say="מעריך שהוא כפולה של פִּי פחות אחת, כותבים כחזקה של החזקה הזאת."),
    P("אם $p$ מחלק את הבסיס, החזקה שקולה לאפס. ובלי ראשוני, המשפט לא חל.", do=show("r-3"),
      say="אם פִּי מחלק את הבסיס, החזקה שקולה לאפס. ובלי ראשוני, המשפט לא חל."),
    P("ובשלב הבא נשתמש בו כדי לחשב חזקות עם כל מעריך. נתראה.", hold=0.6),
], stage='<div class="nt-stack"><div class="nt-big" style="direction:rtl">$p$ ראשוני, וגם $p\\nmid m$</div>'
         '<div class="nt-big">$\\Downarrow$</div><div class="nt-big">$m^{p-1}\\equiv1\\pmod p$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $m^{p-1}\\equiv1\\pmod p$")
         + st.card("r-2", "rule", "🔑 $m^{k(p-1)}=\\left(m^{p-1}\\right)^k\\equiv1$")
         + st.card("r-3", "trap", "⚠️ $p\\mid m\\Rightarrow m^{p-1}\\equiv0$; ובלי ראשוני אין משפט"))

VIDEO = Video("N02", "number_theory", "משפט פרמה הקטן", [title, idea, ex, traps, exam, recap],
              bank={"18B-A-Q4d": None})
