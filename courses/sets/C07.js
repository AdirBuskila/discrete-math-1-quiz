/* sets, level 7 - contrapositive proofs about sets and power sets. ai-verified (tools/verify/needhelp/sets/check.py) */
COURSE_LEVEL("sets", {
  id: "C07", order: 7, icon: "🔍", title: "קונטרה-פוזיטיב בטענות על קבוצות",
  goal: "אחרי השלב הזה אפשר לנסח קונטרה-פוזיטיב של טענת הכלה ולהוכיח אותו בעזרת איבר שמעיד על אי-הכלה.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>הרבה שאלות מבחן הן "נסחו את ה-contrapositive והוכיחו". שתי עובדות עושות את כל העבודה:</p>
    <div class="lesson-rule">🔑 $X\not\subseteq Y$ אם ורק אם <b>קיים</b> $x\in X$ כך ש-$x\notin Y$.<br>
    השלילה של "$X\subseteq Y$ או $Y\subseteq X$" היא "$X\not\subseteq Y$ וגם $Y\not\subseteq X$".<br>
    לכן בקונטרה-פוזיטיב מקבלים איבר מפורש, ומשתמשים בו כדי להראות שהמסקנה נכשלת.</div>
    <div class="lesson-ex">טענה: אם $A\subseteq B$ אז $P(A)\subseteq P(B)$.<br>
    קונטרה-פוזיטיב: אם $P(A)\not\subseteq P(B)$ אז $A\not\subseteq B$.<br>
    הוכחה: קיימת $X\in P(A)$ כך ש-$X\notin P(B)$, כלומר $X\subseteq A$ וגם $X\not\subseteq B$. לכן יש $x\in X$ עם $x\notin B$. אבל $x\in X\subseteq A$, ולכן $x\in A-B$ ו-$A\not\subseteq B$.</div>
    <p>הדוגמה הקלאסית בבחינות: אם $a\in A-B$ וגם $b\in B-A$, אז $\{a,b\}\in P(A\cup B)$ אבל $\{a,b\}\notin P(A)\cup P(B)$.</p>
    <div class="lesson-trap">⚠️ לא מספיק לכתוב את הקונטרה-פוזיטיב: צריך גם להוכיח אותו. ובניסוח שלו התנאים הקבועים ("$A,B,C$ קבוצות לא ריקות") נשארים כמו שהם ולא נשללים.</div>` },
  questions: [
    { id: "C07-Q1",
      question: String.raw`מהו הקונטרה-פוזיטיב של "אם $A\cap B=\varnothing$ אז $A\subseteq B^c$"?`,
      options: [
        { id: "a", value: String.raw`אם $A\not\subseteq B^c$ אז $A\cap B\ne\varnothing$` },
        { id: "b", value: String.raw`אם $A\subseteq B^c$ אז $A\cap B=\varnothing$` },
        { id: "c", value: String.raw`אם $A\cap B\ne\varnothing$ אז $A\not\subseteq B^c$` },
        { id: "d", value: String.raw`$A\cap B=\varnothing$ וגם $A\not\subseteq B^c$` },
      ],
      correctId: "a",
      explanation: String.raw`שוללים את שני החלקים ומחליפים את הסדר. "אם $A\subseteq B^c$ אז $A\cap B=\varnothing$" הוא ההיפוך. "אם $A\cap B\ne\varnothing$ אז $A\not\subseteq B^c$" הוא ההפוך. האפשרות האחרונה היא שלילת הטענה.`,
      recap: String.raw`קונטרה-פוזיטיב: $\neg Q\to\neg P$.` },
    { id: "C07-Q2",
      question: String.raw`$A=\{1,2\}$ ו-$B=\{2,3\}$. איזו קבוצה שייכת ל-$P(A\cup B)$ אבל לא ל-$P(A)\cup P(B)$?`,
      options: [
        { id: "a", value: String.raw`$\{1,3\}$` },
        { id: "b", value: String.raw`$\{1,2\}$` },
        { id: "c", value: String.raw`$\{2\}$` },
        { id: "d", value: String.raw`$\varnothing$` },
      ],
      correctId: "a",
      explanation: String.raw`$\{1,3\}\subseteq A\cup B=\{1,2,3\}$, אבל $3\notin A$ ו-$1\notin B$, ולכן $\{1,3\}$ אינה תת-קבוצה של אף אחת מהן. $\{1,2\}=A\in P(A)$. $\{2\}$ ו-$\varnothing$ מוכלות בשתיהן.`,
      recap: String.raw`איבר מ-$A-B$ ואיבר מ-$B-A$ יחד יוצאים מ-$P(A)\cup P(B)$.` },
    { id: "C07-Q3",
      step: { type: "order",
        prompt: String.raw`סדרו את ההוכחה של "אם $A-B\subseteq C$ אז $A-C\subseteq B$" בדרך הקונטרה-פוזיטיב.`,
        lines: [
          String.raw`קונטרה-פוזיטיב: אם $A-C\not\subseteq B$ אז $A-B\not\subseteq C$.`,
          String.raw`נניח $A-C\not\subseteq B$. אז קיים $x\in A-C$ כך ש-$x\notin B$.`,
          String.raw`כלומר $x\in A$ וגם $x\notin C$ וגם $x\notin B$.`,
          String.raw`לכן $x\in A-B$ אבל $x\notin C$, כלומר $A-B\not\subseteq C$.`,
        ],
        explain: "מנסחים, מניחים את אי-ההכלה ומקבלים איבר מפורש, מפרקים את ההגדרות, ומראים שאותו איבר שובר את ההכלה השנייה." },
      recap: "אי-הכלה נותנת איבר; האיבר הזה שובר את ההכלה האחרת." },
    { id: "C07-Q4",
      question: String.raw`מהי שלילת המסקנה "$A\subseteq B$ או $B\subseteq A$"?`,
      options: [
        { id: "a", value: String.raw`$A\not\subseteq B$ וגם $B\not\subseteq A$` },
        { id: "b", value: String.raw`$A\not\subseteq B$ או $B\not\subseteq A$` },
        { id: "c", value: String.raw`$A\ne B$` },
        { id: "d", value: String.raw`$A\cap B=\varnothing$` },
      ],
      correctId: "a",
      explanation: String.raw`דה-מורגן: שלילת "או" היא "וגם" של השלילות. "$A\not\subseteq B$ או $B\not\subseteq A$" היא שלילת $A=B$. $A\ne B$ חלש מדי ($\{1\}\subseteq\{1,2\}$ ועדיין שונות). חיתוך ריק אינו נדרש: $\{1,2\}$ ו-$\{2,3\}$ אינן מוכלות זו בזו אף שהחיתוך שלהן $\{2\}$.`,
      recap: "שלילת \"או\" = \"וגם\" של השלילות." },
    { bankId: "19A-A-Q2c", recap: String.raw`$C\subseteq A$ או $C\subseteq B$ נותן $C\subseteq A\cup B$; ובכיוון ההפוך $\{1,2\}$ עם $A=\{1\}$ ו-$B=\{2\}$.` },
    { bankId: "25A-A-Q4a", recap: String.raw`$a\in A-B$ ו-$b\in B-A$: הקבוצה $\{a,b\}$ ב-$P(A\cup B)$ ולא ב-$P(A)\cup P(B)$.` },
  ],
});
