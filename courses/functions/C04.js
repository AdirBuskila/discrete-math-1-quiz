/* functions, level 4 - bijections and the inverse function. ai-verified (tools/verify/needhelp/functions/check.py) */
COURSE_LEVEL("functions", {
  id: "C04", order: 4, icon: "↩️", title: "פונקציה הפיכה והפונקציה ההפוכה",
  goal: "אחרי השלב הזה אפשר לזהות פונקציה הפיכה, למצוא את ההפוכה שלה ולבחור תחום וטווח שהופכים פונקציה סופית להפיכה.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>$f:A\to B$ <b>הפיכה</b> אם היא חד-חד-ערכית <b>וגם</b> על. אז לכל $b\in B$ יש מקור יחיד, ומגדירים $f^{-1}:B\to A$ עם $f^{-1}(b)=a$ אם ורק אם $f(a)=b$.</p>
    <div class="lesson-rule">🔑 <b>למציאת ההפוכה:</b> כותבים $y=f(x)$, מבודדים את $x$, ומחליפים שמות.<br>
    <b>בדיקה:</b> $f^{-1}(f(x))=x$ לכל $x\in A$ וגם $f(f^{-1}(y))=y$ לכל $y\in B$.<br>
    <b>בקבוצות סופיות</b> עם $|A|=|B|$: חח"ע אם ורק אם על אם ורק אם הפיכה.</div>
    <div class="lesson-ex">$f:\mathbb{R}\to\mathbb{R}$ עם $f(x)=3x-6$. $y=3x-6$ נותן $x=\frac{y+6}{3}$, ולכן $f^{-1}(y)=\frac{y+6}{3}$.<br>
    בדיקה: $f^{-1}(f(x))=\frac{3x-6+6}{3}=x$.</div>
    <p><b>פונקציה סופית בטבלה:</b> מחשבים את כל הערכים. כדי שתהיה הפיכה, משאירים בתחום מקור אחד לכל ערך (זה נותן חח"ע), והטווח הוא קבוצת הערכים (זה נותן על). $f^{-1}$ פשוט הופכת את הזוגות.</p>
    <div class="lesson-trap">⚠️ פונקציה חח"ע שאינה על אינה הפיכה: $f:\mathbb{Z}\to\mathbb{Z}$ עם $f(x)=2x$ חח"ע, אבל ל-$1$ אין מקור, ולכן אין לה הפוכה מ-$\mathbb{Z}$.</div>` },
  questions: [
    { id: "C04-Q1",
      question: String.raw`$f:\mathbb{R}\to\mathbb{R}$ עם $f(x)=\frac{x-4}{2}$. מהי $f^{-1}$?`,
      options: [
        { id: "a", value: String.raw`$f^{-1}(y)=2y+4$` },
        { id: "b", value: String.raw`$f^{-1}(y)=2y-4$` },
        { id: "c", value: String.raw`$f^{-1}(y)=\frac{2}{y-4}$` },
        { id: "d", value: String.raw`$f^{-1}(y)=\frac{y+4}{2}$` },
      ],
      correctId: "a",
      explanation: String.raw`$y=\frac{x-4}{2}$ נותן $x=2y+4$. בדיקה: $f(2y+4)=\frac{2y}{2}=y$. ב-$2y-4$ הסימן הפוך. $\frac{2}{y-4}$ היא "אחת חלקי", לא פונקציה הפוכה. $\frac{y+4}{2}$ הפכה רק את החיסור ולא את החילוק.`,
      recap: String.raw`מבודדים את $x$: הופכים את הפעולות בסדר הפוך.` },
    { id: "C04-Q2",
      question: String.raw`איזו פונקציה הפיכה?`,
      options: [
        { id: "a", value: String.raw`$f:\mathbb{Z}\to\mathbb{Z}$ עם $f(x)=x+3$` },
        { id: "b", value: String.raw`$f:\mathbb{Z}\to\mathbb{Z}$ עם $f(x)=3x$` },
        { id: "c", value: String.raw`$f:\mathbb{R}\to\mathbb{R}$ עם $f(x)=x^2$` },
        { id: "d", value: String.raw`$f:\mathbb{Z}\to\mathbb{Z}\times\mathbb{Z}$ עם $f(x)=(x,x)$` },
      ],
      correctId: "a",
      explanation: String.raw`$x+3$ חח"ע ועל, וההפוכה $y-3$. $3x$ חח"ע אבל לא על (ל-$1$ אין מקור). $x^2$ לא חח"ע ($1$ ו-$-1$) וגם לא על (אין מקור ל-$-1$). $(x,x)$ חח"ע אבל ל-$(0,1)$ אין מקור.`,
      recap: "הפיכה = חח\"ע וגם על." },
    { id: "C04-Q3",
      step: { type: "numeric",
        prompt: String.raw`$f:\{1,3,4,5,9\}\to A$ מוגדרת $f(k)=\operatorname{lcm}(2,k)$, ו-$A$ היא התמונה, כך ש-$f$ הפיכה. מהו $f^{-1}(10)$?`,
        answer: 5, tol: 0,
        explain: String.raw`הערכים: $\operatorname{lcm}(2,1)=2$ וגם $\operatorname{lcm}(2,3)=6$ וגם $\operatorname{lcm}(2,4)=4$ וגם $\operatorname{lcm}(2,5)=10$ וגם $\operatorname{lcm}(2,9)=18$. כולם שונים, ולכן $f$ הפיכה על $A=\{2,4,6,10,18\}$. הערך $10$ מתקבל רק מ-$5$, ולכן $f^{-1}(10)=5$.` },
      recap: "ההפוכה מחזירה את המקור היחיד של הערך." },
    { id: "C04-Q4",
      question: String.raw`$f:\{1,2,3\}\to\{a,b,c\}$ מוגדרת $f(1)=b$ וגם $f(2)=c$ וגם $f(3)=a$. מהי $f^{-1}(a)$ ומהי $f^{-1}(b)$?`,
      options: [
        { id: "a", value: String.raw`$f^{-1}(a)=3$ וגם $f^{-1}(b)=1$` },
        { id: "b", value: String.raw`$f^{-1}(a)=1$ וגם $f^{-1}(b)=2$` },
        { id: "c", value: String.raw`$f^{-1}(a)=2$ וגם $f^{-1}(b)=3$` },
        { id: "d", value: String.raw`$f^{-1}(a)=3$ וגם $f^{-1}(b)=2$` },
      ],
      correctId: "a",
      explanation: String.raw`$f(3)=a$ ולכן $f^{-1}(a)=3$; $f(1)=b$ ולכן $f^{-1}(b)=1$. בשאר האפשרויות הזוגות לא הופכו נכון.`,
      recap: String.raw`$f^{-1}(b)=a$ אם ורק אם $f(a)=b$.` },
    { bankId: "25A-A-Q1c", recap: String.raw`הערכים $3,12,15,6,9,18$ שונים, ולכן עם $A=\{3,6,9,12,15,18\}$ הפונקציה הפיכה.` },
    { bankId: "22A-B-Q3b", recap: String.raw`משאירים מקור אחד לכל ערך, למשל $\{1,2,3,6\}$, והופכים את הזוגות.` },
  ],
});
