/* logic, level 5 - quantifiers and their negation. ai-verified (tools/verify/needhelp/logic/check.py) */
COURSE_LEVEL("logic", {
  id: "C05", order: 5, icon: "∀", title: "כמתים ושלילת טענות",
  goal: "אחרי השלב הזה אפשר לשלול טענה עם כמה כמתים בלי להשתמש בקשר השלילה.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>הכמת $\forall$ ("לכל") והכמת $\exists$ ("קיים") הופכים טענה כמו $x>3$ לפסוק שיש לו ערך אמת. למשל $\forall x\in\mathbb{N}:\ x\ge0$ אמת, ו-$\exists x\in\mathbb{N}:\ x^2=2$ שקר.</p>
    <div class="lesson-rule">🔑 <b>שלילה:</b> $\neg\forall x\,P(x)\equiv\exists x\,\neg P(x)$ וגם $\neg\exists x\,P(x)\equiv\forall x\,\neg P(x)$.<br>
    עם כמה כמתים: מחליפים <b>כל</b> כמת (לכל ↔ קיים), משאירים את התחומים כמו שהם, ושוללים את התנאי שבסוף. "או" בין כמתים הופך ל"וגם" ולהפך (דה-מורגן).</div>
    <div class="lesson-ex">"לכל $x\in A$ קיים $y\in B$ כך ש-$x<y$".<br>
    שלילה: "קיים $x\in A$ כך שלכל $y\in B$ מתקיים $x\ge y$".<br>
    שימו לב: התחומים $A$ ו-$B$ נשארו, $<$ הפך ל-$\ge$.</div>
    <p>שלילת התנאי בסוף: $=$ הופך ל-$\ne$, $<$ הופך ל-$\ge$, $\le$ הופך ל-$>$.</p>
    <div class="lesson-trap">⚠️ השלילה של $x<y$ היא $x\ge y$ ולא $x>y$. וגם לא שוללים את התחום: "קיים $x\in A$" לא הופך ל"לכל $x\notin A$".</div>` },
  questions: [
    { id: "C05-Q1",
      question: String.raw`מהי השלילה של "לכל $x\in\mathbb{Z}$ מתקיים $x^2\ge x$"?`,
      options: [
        { id: "a", value: String.raw`קיים $x\in\mathbb{Z}$ כך ש-$x^2<x$` },
        { id: "b", value: String.raw`לכל $x\in\mathbb{Z}$ מתקיים $x^2<x$` },
        { id: "c", value: String.raw`קיים $x\in\mathbb{Z}$ כך ש-$x^2\le x$` },
        { id: "d", value: String.raw`קיים $x\notin\mathbb{Z}$ כך ש-$x^2<x$` },
      ],
      correctId: "a",
      explanation: String.raw`"לכל" הופך ל"קיים" ו-$\ge$ הופך ל-$<$. אם נשאיר "לכל" נקבל טענה חזקה יותר מהשלילה. $\le$ אינו השלילה של $\ge$ (שניהם נכונים כש-$x^2=x$). את התחום $\mathbb{Z}$ לא שוללים.`,
      recap: String.raw`$\neg\forall\equiv\exists\neg$, והתחום נשאר.` },
    { id: "C05-Q2",
      question: String.raw`מהי השלילה של "קיים $x\in A$ כך שלכל $y\in B$ מתקיים $x+y=5$"?`,
      options: [
        { id: "a", value: String.raw`לכל $x\in A$ קיים $y\in B$ כך ש-$x+y\ne5$` },
        { id: "b", value: String.raw`לכל $x\in A$ ולכל $y\in B$ מתקיים $x+y\ne5$` },
        { id: "c", value: String.raw`קיים $x\in A$ וקיים $y\in B$ כך ש-$x+y\ne5$` },
        { id: "d", value: String.raw`לכל $x\in A$ קיים $y\in B$ כך ש-$x+y=5$` },
      ],
      correctId: "a",
      explanation: String.raw`מחליפים את שני הכמתים: "קיים $x$" הופך ל"לכל $x$", "לכל $y$" הופך ל"קיים $y$", ו-$=$ הופך ל-$\ne$. האפשרות "לכל $x$ ולכל $y$" לא החליפה את הכמת השני. "קיים $x$ וקיים $y$" לא החליפה את הראשון. האפשרות האחרונה לא שללה את התנאי.`,
      recap: "מחליפים כל כמת ושוללים את התנאי." },
    { id: "C05-Q3",
      question: String.raw`מהי השלילה של "קיים $x\in A$ או קיים $y\in B$ כך ש-$x>y$"?`,
      options: [
        { id: "a", value: String.raw`לכל $x\in A$ ולכל $y\in B$ מתקיים $x\le y$` },
        { id: "b", value: String.raw`לכל $x\in A$ או לכל $y\in B$ מתקיים $x\le y$` },
        { id: "c", value: String.raw`לכל $x\in A$ ולכל $y\in B$ מתקיים $x<y$` },
        { id: "d", value: String.raw`קיים $x\in A$ וקיים $y\in B$ כך ש-$x\le y$` },
      ],
      correctId: "a",
      explanation: String.raw`"קיים ... או קיים" הופך ל"לכל ... ולכל" (דה-מורגן על הכמתים), ו-$>$ הופך ל-$\le$. האפשרות עם "או" לא החליפה את הקשר. $<$ אינו השלילה של $>$. "קיים ... וקיים" לא החליפה את הכמתים.`,
      recap: "\"או\" בין כמתים הופך ל\"וגם\" בשלילה." },
    { id: "C05-Q4",
      question: String.raw`איזו טענה נכונה?`,
      options: [
        { id: "a", value: String.raw`לכל $x\in\mathbb{Z}$ קיים $y\in\mathbb{Z}$ כך ש-$x+y=0$` },
        { id: "b", value: String.raw`קיים $y\in\mathbb{Z}$ כך שלכל $x\in\mathbb{Z}$ מתקיים $x+y=0$` },
        { id: "c", value: String.raw`לכל $x\in\mathbb{N}$ קיים $y\in\mathbb{N}$ כך ש-$x+y=0$` },
        { id: "d", value: String.raw`קיים $x\in\mathbb{Z}$ כך שלכל $y\in\mathbb{Z}$ מתקיים $x<y$` },
      ],
      correctId: "a",
      explanation: String.raw`לכל $x$ שלם בוחרים $y=-x$. כשמחליפים את סדר הכמתים, $y$ אחד צריך להתאים לכל $x$, וזה לא קורה ($x=1$ דורש $y=-1$, ו-$x=2$ דורש $y=-2$). בטבעיים, ל-$x=1$ אין $y\ge0$ עם $x+y=0$. ב-$\mathbb{Z}$ אין מספר קטן מכל השלמים (בפרט הוא לא קטן מעצמו).`,
      recap: String.raw`סדר הכמתים משנה: $\forall x\,\exists y$ מאפשר ל-$y$ להיות תלוי ב-$x$.` },
    { bankId: "18A-A-Q1c", recap: "\"קיים ... או קיים\" הופך ל\"לכל ... ולכל\", ו-$=$ הופך ל-$\\ne$." },
    { bankId: "19A-B-Q1g", recap: "שני כמתי \"לכל\" הופכים ל\"קיים\", ה\"קיים\" הופך ל\"לכל\", ו-$<$ הופך ל-$\\ge$." },
  ],
});
