/* logic, level 7 - proofs about integers: divisibility, primes, gcd and lcm. ai-verified (tools/verify/needhelp/logic/check.py) */
COURSE_LEVEL("logic", {
  id: "C07", order: 7, icon: "🔢", title: "מחלקים, ראשוניים, gcd ו-lcm",
  goal: "אחרי השלב הזה אפשר לחשב gcd ו-lcm מפירוק לראשוניים ובאלגוריתם של אוקלידס, ולהבין את ההוכחה בדרך השלילה שיש אינסוף ראשוניים.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>$a\mid b$ ("$a$ מחלק את $b$") אם קיים $k$ שלם כך ש-$b=ak$. מספר טבעי $p\ge2$ הוא <b>ראשוני</b> אם המחלקים החיוביים היחידים שלו הם $1$ ו-$p$. לפי <b>המשפט היסודי של האריתמטיקה</b>, לכל $n\ge2$ יש פירוק יחיד למכפלת ראשוניים.</p>
    <div class="lesson-rule">🔑 מפרקים את שני המספרים לראשוניים:<br>
    $\gcd(a,b)$: כל ראשוני משותף בחזקה <b>הקטנה</b> מבין השתיים.<br>
    $\operatorname{lcm}(a,b)$: כל ראשוני שמופיע באחד מהם בחזקה <b>הגדולה</b> מבין השתיים.<br>
    ומכאן $\gcd(a,b)\cdot\operatorname{lcm}(a,b)=a\cdot b$.</div>
    <div class="lesson-ex">$84=2^2\cdot3\cdot7$ וגם $90=2\cdot3^2\cdot5$.<br>
    $\gcd(84,90)=2\cdot3=6$ ואילו $\operatorname{lcm}(84,90)=2^2\cdot3^2\cdot5\cdot7=1260$.<br>
    בדיקה: $6\cdot1260=7560=84\cdot90$.</div>
    <p><b>אלגוריתם אוקלידס:</b> $\gcd(a,b)=\gcd(b,\ a\bmod b)$, וממשיכים עד שהשארית $0$. למשל $\gcd(90,84)=\gcd(84,6)=\gcd(6,0)=6$.</p>
    <h3>הוכחה בדרך השלילה: יש אינסוף ראשוניים</h3>
    <p>נניח בשלילה שיש רק $p_1,\dots,p_k$. נגדיר $N=p_1p_2\cdots p_k+1$. ל-$N\ge2$ יש מחלק ראשוני $q$, והוא אחד מה-$p_i$. אבל $p_i$ מחלק את המכפלה, ולכן אם הוא מחלק גם את $N$ הוא מחלק את ההפרש $1$. זו סתירה.</p>
    <div class="lesson-trap">⚠️ $N=p_1\cdots p_k+1$ לא חייב להיות ראשוני בעצמו ($2\cdot3\cdot5\cdot7\cdot11\cdot13+1=30031=59\cdot509$). ההוכחה אומרת רק שיש לו מחלק ראשוני שלא ברשימה.</div>` },
  questions: [
    { id: "C07-Q1",
      step: { type: "numeric",
        prompt: String.raw`חשבו את $\gcd(120,168)$.`,
        answer: 24, tol: 0,
        explain: String.raw`$120=2^3\cdot3\cdot5$ וגם $168=2^3\cdot3\cdot7$. החזקות הקטנות של הראשוניים המשותפים: $2^3\cdot3=24$.` },
      recap: "gcd: הראשוניים המשותפים בחזקה הקטנה." },
    { id: "C07-Q2",
      step: { type: "numeric",
        prompt: String.raw`חשבו את $\operatorname{lcm}(120,168)$.`,
        answer: 840, tol: 0,
        explain: String.raw`החזקות הגדולות: $2^3\cdot3\cdot5\cdot7=840$. בדיקה: $\gcd\cdot\operatorname{lcm}=24\cdot840=20160=120\cdot168$.` },
      recap: "lcm: כל הראשוניים בחזקה הגדולה." },
    { id: "C07-Q3",
      step: { type: "numeric",
        prompt: String.raw`נתון $\gcd(a,b)=6$ וגם $a\cdot b=2160$. מהו $\operatorname{lcm}(a,b)$?`,
        answer: 360, tol: 0,
        explain: String.raw`$\operatorname{lcm}(a,b)=\frac{ab}{\gcd(a,b)}=\frac{2160}{6}=360$. למשל $a=18$ ו-$b=120$.` },
      recap: String.raw`$\gcd\cdot\operatorname{lcm}=ab$.` },
    { id: "C07-Q4",
      step: { type: "numeric",
        prompt: String.raw`באלגוריתם של אוקלידס: $\gcd(252,198)=\gcd(198,54)=\gcd(54,36)=\dots$ מהי התוצאה?`,
        answer: 18, tol: 0,
        explain: String.raw`$54\bmod36=18$, ואז $\gcd(36,18)=\gcd(18,0)=18$.` },
      recap: "אוקלידס: מחליפים את הגדול בשארית עד שמגיעים ל-0." },
    { id: "C07-Q5",
      step: { type: "findbug",
        prompt: String.raw`בהוכחה שיש אינסוף ראשוניים נשתלה טעות בשורה אחת. איזו?`,
        lines: [
          String.raw`נניח בשלילה שיש מספר סופי של ראשוניים $p_1,\dots,p_k$.`,
          String.raw`נגדיר $N=p_1p_2\cdots p_k+1$.`,
          String.raw`$N$ גדול מכל $p_i$ ולכן $N$ ראשוני, בסתירה לכך שהרשימה כוללת את כל הראשוניים.`,
          String.raw`לכן ההנחה שגויה ויש אינסוף ראשוניים.`,
        ],
        bugIndex: 2,
        explain: String.raw`$N$ לא חייב להיות ראשוני ($30031=59\cdot509$). הנימוק הנכון: ל-$N$ יש מחלק ראשוני $q$. אם $q=p_i$ אז $q$ מחלק את $N-p_1\cdots p_k=1$, וזו הסתירה.` },
      recap: String.raw`הסתירה באה ממחלק ראשוני של $N$ שמחלק את $1$, לא מכך ש-$N$ ראשוני.` },
  ],
});
