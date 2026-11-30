/* cardinality, level 1 - equal cardinality through bijections; finite sizes. ai-verified (tools/verify/needhelp/cardinality/check.py) */
COURSE_LEVEL("cardinality", {
  id: "C01", order: 1, icon: "♾️", title: "שוויון עוצמות: התאמה חח\"ע ועל",
  goal: "אחרי השלב הזה אפשר להגדיר מתי לשתי קבוצות אותה עוצמה, להראות זאת בפונקציה הפיכה ולחשב עוצמות של קבוצות סופיות מורכבות.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>לשתי קבוצות $A$ ו-$B$ <b>אותה עוצמה</b>, וכותבים $|A|=|B|$, אם קיימת פונקציה $f:A\to B$ חח"ע ועל. זו ההגדרה גם לקבוצות אינסופיות, שבהן "לספור" אין משמעות.</p>
    <div class="lesson-rule">🔑 $|A|\le|B|$ אם קיימת $f:A\to B$ חד-חד-ערכית (לא חייבת להיות על).<br>
    בפרט, אם $A\subseteq B$ אז $|A|\le|B|$ (הזהות $f(x)=x$ חח"ע).<br>
    בקבוצות סופיות: $|A\times B|=|A||B|$ וגם $|P(A)|=2^{|A|}$.</div>
    <div class="lesson-ex">$|\mathbb{N}|=|\{0,2,4,6,\dots\}|$: הפונקציה $f(n)=2n$ חח"ע (מ-$2n_1=2n_2$ נובע $n_1=n_2$) ועל (כל זוגי $2k$ הוא $f(k)$).<br>
    כלומר לקבוצה אינסופית יכולה להיות אותה עוצמה כמו לתת-קבוצה חלקית שלה.</div>
    <p>לקטעים: $f(x)=a+(b-a)x$ היא התאמה חח"ע ועל מ-$(0,1)$ ל-$(a,b)$, ולכן לכל שני קטעים פתוחים אותה עוצמה.</p>
    <div class="lesson-trap">⚠️ בקבוצות אינסופיות "תת-קבוצה חלקית" לא אומר "עוצמה קטנה יותר". ולהראות שוויון עוצמה צריך פונקציה שהיא <b>גם</b> חח"ע <b>וגם</b> על.</div>` },
  questions: [
    { id: "C01-Q1",
      question: String.raw`איזו פונקציה מראה ש-$|\mathbb{N}|=|\mathbb{N}^*|$ (כאשר $\mathbb{N}^*=\{1,2,3,\dots\}$)?`,
      options: [
        { id: "a", value: String.raw`$f:\mathbb{N}\to\mathbb{N}^*$ עם $f(n)=n+1$` },
        { id: "b", value: String.raw`$f:\mathbb{N}\to\mathbb{N}^*$ עם $f(n)=2n+1$` },
        { id: "c", value: String.raw`$f:\mathbb{N}\to\mathbb{N}^*$ עם $f(n)=n^2+1$` },
        { id: "d", value: String.raw`$f:\mathbb{N}^*\to\mathbb{N}$ עם $f(n)=n$` },
      ],
      correctId: "a",
      explanation: String.raw`$n+1$ חח"ע, ועל כי לכל $m\ge1$ המקור $m-1\in\mathbb{N}$. $2n+1$ ו-$n^2+1$ חח"ע אבל לא על (ל-$2$ אין מקור). $f(n)=n$ מ-$\mathbb{N}^*$ ל-$\mathbb{N}$ חח"ע אבל לא על (ל-$0$ אין מקור).`,
      recap: "שוויון עוצמה: פונקציה חח\"ע וגם על." },
    { id: "C01-Q2",
      question: String.raw`איזו פונקציה היא התאמה חח"ע ועל מ-$(0,1)$ ל-$(2,7)$?`,
      options: [
        { id: "a", value: String.raw`$f(x)=5x+2$` },
        { id: "b", value: String.raw`$f(x)=x+2$` },
        { id: "c", value: String.raw`$f(x)=7x$` },
        { id: "d", value: String.raw`$f(x)=2x+5$` },
      ],
      correctId: "a",
      explanation: String.raw`$f(x)=2+(7-2)x$: $f(0)=2$, $f(1)=7$, והיא עולה ממש. $x+2$ מגיעה רק ל-$(2,3)$. $7x$ מגיעה ל-$(0,7)$ ויוצאת מהקטע. $2x+5$ מגיעה ל-$(5,7)$.`,
      recap: String.raw`$(0,1)\to(a,b)$: $f(x)=a+(b-a)x$.` },
    { id: "C01-Q3",
      step: { type: "numeric",
        prompt: String.raw`$A=\{1,2,3\}$ ו-$B=\{1,2\}$. מהי $|P(A\times B)\times A|$?`,
        answer: 192, tol: 0,
        explain: String.raw`$|A\times B|=6$, ולכן $|P(A\times B)|=2^6=64$, ו-$|P(A\times B)\times A|=64\cdot3=192$.` },
      recap: String.raw`מפרקים מבפנים: מכפלה, חזקה, מכפלה.` },
    { id: "C01-Q4",
      question: String.raw`$A\subsetneq B$ ושתיהן אינסופיות. מה נכון?`,
      options: [
        { id: "a", value: String.raw`$|A|\le|B|$, ושוויון אפשרי` },
        { id: "b", value: String.raw`$|A|<|B|$ תמיד` },
        { id: "c", value: String.raw`$|A|=|B|$ תמיד` },
        { id: "d", value: "אי אפשר להשוות עוצמות של קבוצות אינסופיות" },
      ],
      correctId: "a",
      explanation: String.raw`ההכלה נותנת $|A|\le|B|$ דרך הזהות. לפעמים יש שוויון ($\{0,2,4,\dots\}\subsetneq\mathbb{N}$ ושוות עוצמה), ולפעמים לא ($\mathbb{N}\subsetneq\mathbb{R}$, ונראה בהמשך ש-$|\mathbb{N}|<|\mathbb{R}|$).`,
      recap: "הכלה נותנת ≤, לא בהכרח <." },
    { bankId: "25A-B-Q2b", recap: String.raw`$|P(A)|=2^{100}$ וגם $|P(B\cup C)|=2^{19}$ (האיבר $1$ משותף), ולכן המכפלה $2^{119}$.` },
  ],
});
