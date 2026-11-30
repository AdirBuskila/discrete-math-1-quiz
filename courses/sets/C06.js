/* sets, level 6 - cartesian product and sizes of combined sets. ai-verified (tools/verify/needhelp/sets/check.py) */
COURSE_LEVEL("sets", {
  id: "C06", order: 6, icon: "✖️", title: "מכפלה קרטזית וחישובי גודל",
  goal: "אחרי השלב הזה אפשר לחשב גדלים של מכפלות, חיתוכים, איחודים וקבוצות חזקה, כולל קבוצות של חזקות של ראשוניים.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>ה<b>מכפלה הקרטזית</b> היא קבוצת הזוגות הסדורים: $A\times B=\{(a,b)\mid a\in A,\ b\in B\}$. בזוג סדור הסדר חשוב: $(1,2)\ne(2,1)$.</p>
    <div class="lesson-rule">🔑 $|A\times B|=|A|\cdot|B|$ וגם $|P(A)|=2^{|A|}$ וגם $|A\cup B|=|A|+|B|-|A\cap B|$ וגם $|A-B|=|A|-|A\cap B|$.</div>
    <h3>קבוצות של חזקות של ראשוניים</h3>
    <p>לפי יחידות הפירוק לראשוניים, כל זוג מעריכים נותן מספר אחר. לכן ב-$A=\{2^n3^m\mid n,m\in\{0,\dots,9\}\}$ יש $10\cdot10=100$ איברים. איבר משותף ל-$\{2^n3^m\}$ ול-$\{2^n5^m\}$ חייב להיות חזקה של $2$ בלבד (מעריך $0$ ל-$3$ ול-$5$).</p>
    <div class="lesson-ex">$A=\{2^n3^m\}$ ו-$B=\{2^n5^m\}$, שתיהן עם $n,m\in\{0,\dots,9\}$.<br>
    $A\cap B=\{2^n\mid n\in\{0,\dots,9\}\}$ ולכן $|A\cap B|=10$.<br>
    $|A\cup B|=100+100-10=190$ ואילו $|P(A\times B)|=2^{100\cdot100}=2^{10000}$.</div>
    <div class="lesson-trap">⚠️ $A\times B\ne B\times A$ בדרך כלל, אבל הן שוות כשאחת הקבוצות ריקה (שתיהן ריקות) או כש-$A=B$. וגם $|P(A)\times P(B)|=2^{|A|}\cdot2^{|B|}$, לא $2^{|A|\cdot|B|}$.</div>` },
  questions: [
    { id: "C06-Q1",
      step: { type: "numeric",
        prompt: String.raw`$A=\{1,2,3\}$ ו-$B=\{x,y\}$. כמה איברים יש ב-$P(A\times B)$?`,
        answer: 64, tol: 0,
        explain: String.raw`$|A\times B|=3\cdot2=6$, ולכן $|P(A\times B)|=2^6=64$.` },
      recap: String.raw`$|P(A\times B)|=2^{|A|\cdot|B|}$.` },
    { id: "C06-Q2",
      step: { type: "numeric",
        prompt: String.raw`$A=\{1,2,3\}$ ו-$B=\{x,y\}$. כמה איברים יש ב-$P(A)\times P(B)$?`,
        answer: 32, tol: 0,
        explain: String.raw`$|P(A)|=8$ וגם $|P(B)|=4$, ולכן $|P(A)\times P(B)|=8\cdot4=32$. זה שונה מ-$|P(A\times B)|=64$.` },
      recap: String.raw`$|P(A)\times P(B)|=2^{|A|}\cdot2^{|B|}$.` },
    { id: "C06-Q3",
      step: { type: "numeric",
        prompt: String.raw`$A=\{3^n5^m\mid n,m\in\{0,\dots,4\}\}$ ו-$B=\{5^n7^m\mid n,m\in\{0,\dots,4\}\}$. כמה איברים יש ב-$A\cup B$?`,
        answer: 45, tol: 0,
        explain: String.raw`$|A|=|B|=5\cdot5=25$. האיברים המשותפים הם חזקות של $5$ בלבד: $5^0,\dots,5^4$, כלומר $5$ איברים. $|A\cup B|=25+25-5=45$.` },
      recap: "החיתוך: רק הראשוני המשותף, עם מעריך 0 לשאר." },
    { id: "C06-Q4",
      question: String.raw`איזה זוג קבוצות שונות $A\ne B$ מקיים $A\times B=B\times A$?`,
      options: [
        { id: "a", value: String.raw`$A=\varnothing$ וגם $B=\{1\}$` },
        { id: "b", value: String.raw`$A=\{1\}$ וגם $B=\{2\}$` },
        { id: "c", value: String.raw`$A=\{1\}$ וגם $B=\{1,2\}$` },
        { id: "d", value: "אין זוג כזה" },
      ],
      correctId: "a",
      explanation: String.raw`אם $A=\varnothing$ אז $A\times B=\varnothing=B\times A$. עם $A=\{1\}$ ו-$B=\{2\}$: $\{(1,2)\}\ne\{(2,1)\}$. עם $A=\{1\}$ ו-$B=\{1,2\}$: $(1,2)\in A\times B$ אבל $(1,2)\notin B\times A$ (כי $2\notin A$). לכן קיים זוג כזה.`,
      recap: "מכפלה עם קבוצה ריקה היא ריקה, משני הצדדים." },
    { bankId: "18B-A-Q1a", recap: String.raw`$\{1\}\times\{2\}\ne\{2\}\times\{1\}$, ועם קבוצה ריקה שתי המכפלות ריקות.` },
    { bankId: "23A-B-Q3b", recap: String.raw`$|A\cap B|=10$ (חזקות של $5$), $|A\cup B|=190$ ו-$|A\times B|=10000$.` },
  ],
});
