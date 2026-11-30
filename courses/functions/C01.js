/* functions, level 1 - what a function is: domain, codomain, image. ai-verified (tools/verify/needhelp/functions/check.py) */
COURSE_LEVEL("functions", {
  id: "C01", order: 1, icon: "🔁", title: "מהי פונקציה: תחום, טווח ותמונה",
  goal: "אחרי השלב הזה אפשר לבדוק אם יחס הוא פונקציה, לחשב תמונה של קבוצה ולספור את כל הפונקציות בין שתי קבוצות סופיות.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p><b>פונקציה</b> $f:A\to B$ היא יחס $f\subseteq A\times B$ שבו לכל $a\in A$ יש <b>בדיוק</b> $b\in B$ אחד עם $(a,b)\in f$. כותבים $f(a)=b$. $A$ הוא <b>התחום</b> ו-$B$ <b>הטווח</b>.</p>
    <div class="lesson-rule">🔑 <b>תמונה</b> של $X\subseteq A$: $f(X)=\{f(x)\mid x\in X\}$. התמונה של כל התחום $f(A)$ מוכלת בטווח $B$, ולא חייבת להיות שווה לו.<br>
    <b>מספר הפונקציות</b> $f:A\to B$ הוא $|B|^{|A|}$: לכל אחד מ-$|A|$ האיברים בוחרים ערך מתוך $|B|$.</div>
    <div class="lesson-ex">$A=\{1,2,3\}$ ו-$B=\{a,b\}$.<br>
    $\{(1,a),(2,a),(3,b)\}$ היא פונקציה, והתמונה שלה $\{a,b\}$.<br>
    $\{(1,a),(1,b),(2,a),(3,a)\}$ אינה פונקציה: ל-$1$ שני ערכים.<br>
    $\{(1,a),(2,b)\}$ אינה פונקציה מ-$A$: ל-$3$ אין ערך.<br>
    יש $2^3=8$ פונקציות $f:A\to B$.</div>
    <div class="lesson-trap">⚠️ מספר הפונקציות הוא $|B|^{|A|}$ ולא $|A|^{|B|}$: הבסיס הוא מספר הבחירות (הטווח), והמעריך הוא מספר האיברים שבוחרים להם (התחום).</div>` },
  questions: [
    { id: "C01-Q1",
      question: String.raw`$A=\{1,2,3\}$ ו-$B=\{4,5\}$. איזה יחס הוא פונקציה $f:A\to B$?`,
      options: [
        { id: "a", value: String.raw`$\{(1,5),(2,5),(3,5)\}$` },
        { id: "b", value: String.raw`$\{(1,4),(2,5)\}$` },
        { id: "c", value: String.raw`$\{(1,4),(1,5),(2,4),(3,5)\}$` },
        { id: "d", value: String.raw`$\{(4,1),(5,2)\}$` },
      ],
      correctId: "a",
      explanation: String.raw`לכל איבר של $A$ ערך אחד בדיוק (מותר שכולם יקבלו את אותו ערך). ב-$\{(1,4),(2,5)\}$ ל-$3$ אין ערך. ב-$\{(1,4),(1,5),\dots\}$ ל-$1$ שני ערכים. $\{(4,1),(5,2)\}$ הוא יחס מ-$B$ ל-$A$, לא מ-$A$ ל-$B$.`,
      recap: "פונקציה: לכל איבר בתחום ערך אחד בדיוק." },
    { id: "C01-Q2",
      step: { type: "numeric",
        prompt: String.raw`$f:\{1,2,\dots,6\}\to\mathbb{Z}$ מוגדרת $f(k)=k^2\bmod 5$. כמה איברים יש בתמונה $f(\{1,\dots,6\})$?`,
        answer: 3, tol: 0,
        explain: String.raw`$f(1)=1$, $f(2)=4$, $f(3)=4$, $f(4)=1$, $f(5)=0$, $f(6)=1$. התמונה $\{0,1,4\}$ עם $3$ איברים.` },
      recap: "תמונה: מחשבים את כל הערכים ולוקחים כל ערך פעם אחת." },
    { id: "C01-Q3",
      step: { type: "numeric",
        prompt: String.raw`כמה פונקציות $f:\{1,2,3\}\to\{1,2,3,4\}$ יש?`,
        answer: 64, tol: 0,
        explain: String.raw`לכל אחד משלושת האיברים $4$ ערכים אפשריים: $4^3=64$.` },
      recap: String.raw`מספר הפונקציות $|B|^{|A|}$.` },
    { id: "C01-Q4",
      step: { type: "numeric",
        prompt: String.raw`כמה פונקציות $f:\{1,2,3,4\}\to\{0,1\}$ מקיימות $f(1)=f(2)$?`,
        answer: 8, tol: 0,
        explain: String.raw`בוחרים ערך משותף ל-$f(1)$ ול-$f(2)$ (שתי אפשרויות), וערכים ל-$f(3)$ ול-$f(4)$ (שתיים לכל אחד): $2\cdot2\cdot2=8$.` },
      recap: "אילוץ ששני ערכים שווים הופך אותם לבחירה אחת." },
    { bankId: "19S-A-Q4a", recap: String.raw`ארבעה איברים בתחום, שישה ערכים אפשריים לכל אחד: $6^4$.` },
  ],
});
