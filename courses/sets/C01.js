/* sets, level 1 - membership and inclusion. ai-verified (tools/verify/needhelp/sets/check.py) */
COURSE_LEVEL("sets", {
  id: "C01", order: 1, icon: "🧺", title: "שייכות, הכלה והקבוצה הריקה",
  goal: "אחרי השלב הזה אפשר להבחין בין שייכות להכלה, לספור את איברי קבוצה שאיבריה הם קבוצות ולהשוות קבוצות.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>קבוצה נקבעת רק לפי האיברים שלה: הסדר והחזרות לא משנים, ולכן $\{1,2,2\}=\{2,1\}$. איבר של קבוצה יכול להיות בעצמו קבוצה.</p>
    <div class="lesson-rule">🔑 $x\in A$: $x$ הוא <b>איבר</b> של $A$.<br>
    $B\subseteq A$: כל איבר של $B$ הוא איבר של $A$ (<b>הכלה</b>).<br>
    $A=B$ אם ורק אם $A\subseteq B$ וגם $B\subseteq A$.<br>
    הקבוצה הריקה $\varnothing$ מוכלת בכל קבוצה, אבל היא <b>איבר</b> רק של קבוצה שרשומה בה במפורש.</div>
    <div class="lesson-ex">$A=\{1,\{1\},\{1,2\}\}$. ל-$A$ יש $3$ איברים: המספר $1$, הקבוצה $\{1\}$ והקבוצה $\{1,2\}$.<br>
    $1\in A$ וגם $\{1\}\in A$ וגם $\{1\}\subseteq A$ (כי $1\in A$).<br>
    $2\notin A$ ולכן $\{1,2\}\not\subseteq A$, אבל $\{1,2\}\in A$.</div>
    <div class="lesson-trap">⚠️ $\varnothing$ ו-$\{\varnothing\}$ שונות: הראשונה ריקה ($|\varnothing|=0$) והשנייה מכילה איבר אחד ($|\{\varnothing\}|=1$). ובספירת איברים, קבוצה פנימית נספרת כאיבר אחד, כמה שלא יהיה בתוכה.</div>` },
  questions: [
    { id: "C01-Q1",
      step: { type: "numeric",
        prompt: String.raw`כמה איברים יש בקבוצה $\{\varnothing,\{\varnothing\},\{1,2,3\},1,\{1,2,3\}\}$?`,
        answer: 4, tol: 0,
        explain: String.raw`האיברים השונים: $\varnothing$ ואחריו $\{\varnothing\}$ ואחריו $\{1,2,3\}$ ואחריו $1$. הקבוצה $\{1,2,3\}$ מופיעה פעמיים ונספרת פעם אחת, וכל קבוצה פנימית היא איבר אחד.` },
      recap: "קבוצה פנימית = איבר אחד. חזרות לא נספרות." },
    { id: "C01-Q2",
      question: String.raw`$A=\{1,\{2\},\{1,3\}\}$. איזו טענה נכונה?`,
      options: [
        { id: "a", value: String.raw`$\{\{2\}\}\subseteq A$` },
        { id: "b", value: String.raw`$2\in A$` },
        { id: "c", value: String.raw`$\{1,3\}\subseteq A$` },
        { id: "d", value: String.raw`$\{2\}\subseteq A$` },
      ],
      correctId: "a",
      explanation: String.raw`$\{2\}\in A$, ולכן הקבוצה שאיברה היחיד הוא $\{2\}$ מוכלת ב-$A$. המספר $2$ אינו איבר של $A$, ולכן גם $\{2\}\not\subseteq A$. ו-$3\notin A$, ולכן $\{1,3\}\not\subseteq A$ (אף ש-$\{1,3\}\in A$).`,
      recap: String.raw`$\{x\}\subseteq A$ אם ורק אם $x\in A$.` },
    { id: "C01-Q3",
      question: String.raw`איזו טענה שקרית?`,
      options: [
        { id: "a", value: String.raw`$\varnothing\in\varnothing$` },
        { id: "b", value: String.raw`$\varnothing\subseteq\varnothing$` },
        { id: "c", value: String.raw`$\varnothing\in\{\varnothing\}$` },
        { id: "d", value: String.raw`$\varnothing\subseteq\{\varnothing\}$` },
      ],
      correctId: "a",
      explanation: String.raw`לקבוצה הריקה אין איברים, ולכן שום דבר אינו איבר שלה, גם לא $\varnothing$. הקבוצה הריקה מוכלת בכל קבוצה (גם בעצמה). $\{\varnothing\}$ היא קבוצה שאיברה היחיד הוא $\varnothing$.`,
      recap: String.raw`$\varnothing$ מוכלת בכל קבוצה, אבל אין לה איברים.` },
    { id: "C01-Q4",
      question: String.raw`איזה זוג קבוצות שוות?`,
      options: [
        { id: "a", value: String.raw`$\{1,2,2,3\}$ מול $\{3,2,1\}$` },
        { id: "b", value: String.raw`$\{1,\{2\}\}$ מול $\{1,2\}$` },
        { id: "c", value: String.raw`$\varnothing$ מול $\{\varnothing\}$` },
        { id: "d", value: String.raw`$\{\{1,2\}\}$ מול $\{1,2\}$` },
      ],
      correctId: "a",
      explanation: String.raw`בשתי הקבוצות הראשונות אותם איברים: $1$, $2$ ו-$3$; סדר וחזרות לא משנים. $\{2\}\ne2$, ולכן $\{1,\{2\}\}\ne\{1,2\}$. $\varnothing$ ריקה ו-$\{\varnothing\}$ לא. $\{\{1,2\}\}$ היא קבוצה עם איבר אחד, ו-$\{1,2\}$ עם שניים.`,
      recap: "קבוצות שוות = אותם איברים בדיוק." },
    { id: "C01-Q5",
      step: { type: "numeric",
        prompt: String.raw`$A=\{1,2,\{1,2\}\}$. כמה מהקבוצות הבאות מוכלות ב-$A$: $\{1\}$, $\{\{1,2\}\}$, $\{1,2\}$, $\{\{1\}\}$, $\varnothing$?`,
        answer: 4, tol: 0,
        explain: String.raw`$\{1\}$ מוכלת כי $1\in A$. $\{\{1,2\}\}$ מוכלת כי $\{1,2\}\in A$. $\{1,2\}$ מוכלת כי $1\in A$ וגם $2\in A$. $\varnothing$ מוכלת תמיד. $\{\{1\}\}$ לא מוכלת כי $\{1\}\notin A$. סך הכול $4$.` },
      recap: "הכלה: כל איבר של הקבוצה הקטנה צריך להיות איבר של הגדולה." },
  ],
});
