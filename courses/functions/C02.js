/* functions, level 2 - injective functions. ai-verified (tools/verify/needhelp/functions/check.py) */
COURSE_LEVEL("functions", {
  id: "C02", order: 2, icon: "🎯", title: "פונקציה חד-חד-ערכית",
  goal: "אחרי השלב הזה אפשר להוכיח שפונקציה חד-חד-ערכית לפי ההגדרה, להפריך זאת בשני איברים שונים עם אותו ערך ולספור פונקציות חד-חד-ערכיות.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>$f:A\to B$ <b>חד-חד-ערכית</b> (חח"ע) אם איברים שונים מקבלים ערכים שונים:</p>
    <div class="lesson-rule">🔑 לכל $x_1,x_2\in A$: אם $f(x_1)=f(x_2)$ אז $x_1=x_2$.<br>
    <b>להוכחה:</b> מניחים $f(x_1)=f(x_2)$ ומגיעים אלגברית ל-$x_1=x_2$.<br>
    <b>להפרכה:</b> מציגים $x_1\ne x_2$ עם $f(x_1)=f(x_2)$.</div>
    <div class="lesson-ex">$f:\mathbb{Z}\to\mathbb{Z}\times\mathbb{Z}$ עם $f(x)=(x+1,\ 3x)$.<br>
    נניח $f(x_1)=f(x_2)$. אז $x_1+1=x_2+1$ (רכיב ראשון), ולכן $x_1=x_2$. לכן $f$ חח"ע.<br>
    לעומת זאת $g(x)=x^2$ על $\mathbb{Z}$ אינה חח"ע: $g(1)=g(-1)=1$.</div>
    <p>פונקציה על זוגות כמו $f(m,n)=2^m3^n$ היא חח"ע לפי <b>יחידות הפירוק לראשוניים</b>: מ-$2^m3^n=2^k3^l$ נובע $m=k$ וגם $n=l$.</p>
    <p><b>ספירה:</b> מספר הפונקציות החח"ע מ-$k$ איברים ל-$n$ איברים ($k\le n$) הוא $n(n-1)\cdots(n-k+1)=\frac{n!}{(n-k)!}$. אם $k>n$ אין אף אחת.</p>
    <div class="lesson-trap">⚠️ להראות ש"$x_1\ne x_2$ נותן $f(x_1)\ne f(x_2)$" על דוגמה אחת לא מוכיח דבר. ההוכחה צריכה $x_1$ ו-$x_2$ כלליים.</div>` },
  questions: [
    { id: "C02-Q1",
      question: String.raw`איזו פונקציה $f:\mathbb{Z}\to\mathbb{Z}$ היא חד-חד-ערכית?`,
      options: [
        { id: "a", value: String.raw`$f(x)=3x-7$` },
        { id: "b", value: String.raw`$f(x)=x^2+1$` },
        { id: "c", value: String.raw`$f(x)=|x|$` },
        { id: "d", value: String.raw`$f(x)=x(x-1)$` },
      ],
      correctId: "a",
      explanation: String.raw`$3x_1-7=3x_2-7$ נותן $x_1=x_2$. $x^2+1$ ו-$|x|$ נותנות אותו ערך ל-$1$ ול-$-1$. $x(x-1)$ שווה $0$ גם ב-$0$ וגם ב-$1$.`,
      recap: "להפרכה מספיקים שני איברים שונים עם אותו ערך." },
    { id: "C02-Q2",
      step: { type: "order",
        prompt: String.raw`סדרו את ההוכחה ש-$f:\mathbb{R}\to\mathbb{R}$ עם $f(x)=5x+2$ חד-חד-ערכית.`,
        lines: [
          String.raw`יהיו $x_1,x_2\in\mathbb{R}$ כך ש-$f(x_1)=f(x_2)$.`,
          String.raw`אז $5x_1+2=5x_2+2$.`,
          String.raw`מחסירים $2$ ומחלקים ב-$5$: $x_1=x_2$.`,
          String.raw`לכן $f$ חד-חד-ערכית.`,
        ],
        explain: "מניחים ערכים שווים לשני איברים כלליים, מציבים את הכלל ומגיעים לשוויון האיברים." },
      recap: String.raw`הוכחת חח"ע: מ-$f(x_1)=f(x_2)$ מגיעים ל-$x_1=x_2$.` },
    { id: "C02-Q3",
      step: { type: "numeric",
        prompt: String.raw`כמה פונקציות חד-חד-ערכיות $f:\{1,2,3\}\to\{1,2,\dots,6\}$ יש?`,
        answer: 120, tol: 0,
        explain: String.raw`$f(1)$: $6$ אפשרויות, $f(2)$: $5$ (שונה מ-$f(1)$), $f(3)$: $4$. סך הכול $6\cdot5\cdot4=120$.` },
      recap: String.raw`חח"ע מ-$k$ ל-$n$: $n(n-1)\cdots(n-k+1)$.` },
    { id: "C02-Q4",
      question: String.raw`$f:\mathbb{N}\times\mathbb{N}\to\mathbb{N}$ מוגדרת $f(m,n)=2^m3^n$. מה נכון?`,
      options: [
        { id: "a", value: String.raw`$f$ חח"ע לפי יחידות הפירוק לראשוניים` },
        { id: "b", value: String.raw`$f$ אינה חח"ע כי $f(1,0)=f(0,1)$` },
        { id: "c", value: String.raw`$f$ אינה חח"ע כי $f(0,0)=f(1,1)$` },
        { id: "d", value: String.raw`$f$ חח"ע כי $f(1,2)\ne f(2,1)$` },
      ],
      correctId: "a",
      explanation: String.raw`$2^m3^n=2^k3^l$ גורר $m=k$ וגם $n=l$ (לפי הפירוק היחיד, ועבור הערך $1$ כל המעריכים $0$). $f(1,0)=2\ne3=f(0,1)$ וגם $f(0,0)=1\ne6=f(1,1)$. דוגמה אחת של ערכים שונים אינה הוכחה.`,
      recap: "חזקות של ראשוניים שונים: פירוק יחיד נותן חח\"ע." },
    { bankId: "24A-A-Q1c", recap: String.raw`מ-$x_1^3=x_2^3$ לוקחים שורש שלישי (חח"ע על $\mathbb{R}$) ומקבלים $x_1=x_2$.` },
    { bankId: "19A-A-Q1e", recap: String.raw`$5\cdot4\cdot3=60$ פונקציות חח"ע.` },
  ],
});
