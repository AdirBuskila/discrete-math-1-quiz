/* functions, level 3 - surjective functions. ai-verified (tools/verify/needhelp/functions/check.py) */
COURSE_LEVEL("functions", {
  id: "C03", order: 3, icon: "🎯", title: "פונקציה על",
  goal: "אחרי השלב הזה אפשר להוכיח שפונקציה היא על בעזרת מקור מפורש, להפריך זאת בערך בלי מקור ולבחור טווח שהופך פונקציה לעל.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>$f:A\to B$ היא <b>על</b> אם לכל $b\in B$ קיים $a\in A$ עם $f(a)=b$. במילים אחרות $f(A)=B$: התמונה היא כל הטווח.</p>
    <div class="lesson-rule">🔑 <b>להוכחה:</b> לוקחים $b\in B$ כללי ו<b>מציגים</b> מקור: פותרים $f(a)=b$ ובודקים שה-$a$ שמצאנו שייך לתחום.<br>
    <b>להפרכה:</b> מציגים $b\in B$ אחד שאין לו מקור.<br>
    <b>לבחור טווח</b> שבו $f$ על: הטווח הוא בדיוק התמונה $f(A)$.</div>
    <div class="lesson-ex">$f:\mathbb{Z}\to\mathbb{Z}$ עם $f(x)=x+4$ היא על: לכל $b$ המקור $a=b-4\in\mathbb{Z}$.<br>
    $g:\mathbb{Z}\to\mathbb{Z}$ עם $g(x)=2x$ אינה על: ל-$1$ אין מקור, כי $2x=1$ נותן $x=\frac12\notin\mathbb{Z}$.<br>
    $h:\{1,\dots,6\}\to A$ עם $h(k)=\gcd(k,4)$: הערכים הם $1,2,1,4,1,2$, ולכן $h$ על בדיוק כש-$A=\{1,2,4\}$.</div>
    <div class="lesson-trap">⚠️ התשובה לשאלת "על" תלויה בטווח: $g(x)=2x$ אינה על $\mathbb{Z}$ אבל כן על לקבוצת הזוגיים. ופתרון של $f(a)=b$ שיוצא מחוץ לתחום אינו מקור.</div>` },
  questions: [
    { id: "C03-Q1",
      question: String.raw`איזו פונקציה $f:\mathbb{Z}\to\mathbb{Z}$ היא על?`,
      options: [
        { id: "a", value: String.raw`$f(x)=7-x$` },
        { id: "b", value: String.raw`$f(x)=3x$` },
        { id: "c", value: String.raw`$f(x)=x^2$` },
        { id: "d", value: String.raw`$f(x)=2x+1$` },
      ],
      correctId: "a",
      explanation: String.raw`לכל $b$ המקור $a=7-b$ שלם. ל-$1$ אין מקור ב-$3x$. ל-$-1$ אין מקור ב-$x^2$. ל-$0$ אין מקור ב-$2x+1$ (כי $x=-\frac12$).`,
      recap: "על: לכל ערך בטווח פותרים ומוצאים מקור בתחום." },
    { id: "C03-Q2",
      step: { type: "numeric",
        prompt: String.raw`$f:\mathbb{N}^*\to A$ מוגדרת $f(x)=\gcd(18,x)$. כמה איברים צריכים להיות ב-$A$ כדי ש-$f$ תהיה על?`,
        answer: 6, tol: 0,
        explain: String.raw`$\gcd(18,x)$ הוא תמיד מחלק של $18$, וכל מחלק $d$ מתקבל ב-$x=d$. המחלקים: $1,2,3,6,9,18$, כלומר $6$ איברים.` },
      recap: String.raw`הטווח שבו $f$ על הוא התמונה. כאן התמונה היא מחלקי $18$.` },
    { id: "C03-Q3",
      question: String.raw`$f:\mathbb{N}\times\mathbb{N}\to\mathbb{N}^*$ מוגדרת $f(m,n)=2^m3^n$ ($\mathbb{N}^*$ הם הטבעיים החיוביים). למה $f$ אינה על?`,
      options: [
        { id: "a", value: String.raw`ל-$5$ אין מקור, כי בפירוק של $2^m3^n$ אין $5$` },
        { id: "b", value: String.raw`ל-$1$ אין מקור` },
        { id: "c", value: String.raw`כי $f(1,0)\ne f(0,1)$` },
        { id: "d", value: String.raw`$f$ כן על` },
      ],
      correctId: "a",
      explanation: String.raw`לפי יחידות הפירוק לראשוניים, $5$ אינו מהצורה $2^m3^n$. ל-$1$ יש מקור: $f(0,0)=1$. שני ערכים שונים קשורים לחח"ע, לא ל"על".`,
      recap: "להפרכת \"על\": ערך אחד בלי מקור." },
    { id: "C03-Q4",
      step: { type: "numeric",
        prompt: String.raw`כמה פונקציות על $f:\{1,2,3\}\to\{a,b\}$ יש?`,
        answer: 6, tol: 0,
        explain: String.raw`מכל $2^3=8$ הפונקציות מורידים את שתי הקבועות (שכל הערכים $a$ או שכולם $b$): $8-2=6$.` },
      recap: "על לשני ערכים: הכול פחות הפונקציות הקבועות." },
    { bankId: "25A-B-Q1c", recap: String.raw`$\gcd(12,x)$ הוא מחלק של $12$, וכל מחלק $d$ מתקבל ב-$x=d$.` },
    { bankId: "22A-A-Q3b", recap: String.raw`מחשבים את ששת הערכים ולוקחים את התמונה: $\{2,3,5,6\}$.` },
  ],
});
