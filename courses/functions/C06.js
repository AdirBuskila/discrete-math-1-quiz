/* functions, level 6 - counting functions with conditions. ai-verified (tools/verify/needhelp/functions/check.py) */
COURSE_LEVEL("functions", {
  id: "C06", order: 6, icon: "🧮", title: "ספירת פונקציות עם תנאים",
  goal: "אחרי השלב הזה אפשר לספור פונקציות הפיכות שמעבירות קבוצה לעצמה, פונקציות שאינן חח\"ע ופונקציות חח\"ע עם אילוץ.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>שלוש נוסחאות, עבור $|A|=k$ וגם $|B|=n$:</p>
    <div class="lesson-rule">🔑 כל הפונקציות $f:A\to B$: $n^k$.<br>
    החד-חד-ערכיות: $n(n-1)\cdots(n-k+1)$.<br>
    ההפיכות $f:A\to A$ (תמורות): $k!$.<br>
    "לא חח"ע" = הכול פחות החח"ע.</div>
    <h3>התנאי $f(X)=X$</h3>
    <p>אם $f:A\to A$ הפיכה וגם $f(X)=X$, אז $f$ מעבירה את $X$ לעצמה בהתאמה, ובגלל החח"ע גם $f(A-X)=A-X$. לכן סופרים בנפרד ומכפילים: $|X|!\cdot|A-X|!$.</p>
    <div class="lesson-ex">$A=\{1,\dots,6\}$. כמה $f:A\to A$ הפיכות מקיימות $f(\{1,2\})=\{1,2\}$?<br>
    על $\{1,2\}$ יש $2!$ אפשרויות, ועל $\{3,4,5,6\}$ יש $4!$. סך הכול $2\cdot24=48$.</div>
    <div class="lesson-trap">⚠️ $f(X)=X$ אינו אומר $f(x)=x$ לכל $x\in X$: האיברים יכולים להתחלף ביניהם בתוך $X$. ובפונקציה שאינה הפיכה התנאי לא מכריח את $f(A-X)=A-X$.</div>` },
  questions: [
    { id: "C06-Q1",
      step: { type: "numeric",
        prompt: String.raw`כמה פונקציות $f:\{1,2,3\}\to\{1,2,3\}$ אינן חד-חד-ערכיות?`,
        answer: 21, tol: 0,
        explain: String.raw`כל הפונקציות: $3^3=27$. החח"ע: $3!=6$. לכן $27-6=21$.` },
      recap: "לא חח\"ע = הכול פחות החח\"ע." },
    { id: "C06-Q2",
      step: { type: "numeric",
        prompt: String.raw`כמה פונקציות הפיכות $f:\{1,\dots,8\}\to\{1,\dots,8\}$ מקיימות $f(\{1,2,3\})=\{1,2,3\}$?`,
        answer: 720, tol: 0,
        explain: String.raw`$3!$ על $\{1,2,3\}$ ו-$5!$ על שאר חמשת האיברים: $6\cdot120=720$.` },
      recap: String.raw`הפיכה עם $f(X)=X$: $|X|!\cdot|A-X|!$.` },
    { id: "C06-Q3",
      step: { type: "numeric",
        prompt: String.raw`כמה פונקציות הפיכות $f:\{1,\dots,5\}\to\{1,\dots,5\}$ מקיימות $f(1)=1$?`,
        answer: 24, tol: 0,
        explain: String.raw`$1$ קבוע, וארבעת האחרים מתחלפים ביניהם בכל דרך: $4!=24$.` },
      recap: "ערך קבוע מוריד איבר אחד מהתמורה." },
    { id: "C06-Q4",
      step: { type: "numeric",
        prompt: String.raw`כמה פונקציות חד-חד-ערכיות $f:\{1,2,3\}\to\{1,\dots,5\}$ מקיימות $f(1)=5$?`,
        answer: 12, tol: 0,
        explain: String.raw`$f(1)=5$ קבוע. $f(2)$ מתוך $4$ הערכים הנותרים, ו-$f(3)$ מתוך $3$: $4\cdot3=12$.` },
      recap: "חח\"ע עם ערך קבוע: ממשיכים לבחור מהערכים שנותרו." },
    { bankId: "18B-A-Q4b", recap: String.raw`$3!$ על $\{1,2,3\}$ ו-$4!$ על השאר: $144$.` },
    { bankId: "19A-B-Q4a", recap: String.raw`כל הפונקציות $10^{10}$ פחות החח"ע $10!$.` },
  ],
});
