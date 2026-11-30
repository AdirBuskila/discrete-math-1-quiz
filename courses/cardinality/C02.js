/* cardinality, level 2 - countable sets. ai-verified (tools/verify/needhelp/cardinality/check.py) */
COURSE_LEVEL("cardinality", {
  id: "C02", order: 2, icon: "🔢", title: "קבוצות בנות מנייה",
  goal: String.raw`אחרי השלב הזה אפשר להראות שקבוצה היא בת מנייה בעזרת סידור בסדרה, ולדעת ש-$\mathbb{Z}$ וגם $\mathbb{N}\times\mathbb{N}$ וגם $\mathbb{Q}$ בנות מנייה.`,
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>קבוצה אינסופית $A$ היא <b>בת מנייה</b> אם $|A|=|\mathbb{N}|$. העוצמה הזו מסומנת $\aleph_0$. בפועל: אפשר לסדר את כל איברי $A$ בסדרה $a_0,a_1,a_2,\dots$ שבה כל איבר מופיע פעם אחת.</p>
    <div class="lesson-rule">🔑 $\mathbb{Z}$ בת מנייה: $0,1,-1,2,-2,3,-3,\dots$ (הפונקציה שולחת זוגיים לאי-שליליים ואי-זוגיים לשליליים).<br>
    $\mathbb{N}\times\mathbb{N}$ בת מנייה: עוברים על האלכסונים $m+n=0,1,2,\dots$, ובכל אלכסון יש מספר סופי של זוגות.<br>
    $\mathbb{Q}$ בת מנייה: כל רציונלי הוא $\frac pq$, וזה זוג של שלמים.<br>
    כל תת-קבוצה אינסופית של קבוצה בת מנייה היא בת מנייה.</div>
    <div class="lesson-ex">הפונקציה $f:\mathbb{N}\times\mathbb{N}\to\mathbb{N}^*$ עם $f(m,n)=2^m3^n$ חח"ע (יחידות הפירוק), ולכן $|\mathbb{N}\times\mathbb{N}|\le|\mathbb{N}|$. וההכלה $\{(m,0)\}$ נותנת את הכיוון השני.</div>
    <div class="lesson-trap">⚠️ את $\mathbb{Q}$ אי אפשר לסדר "לפי הגודל" (אין רציונלי הבא אחרי $0$), אבל זה לא אומר שהיא לא בת מנייה: מספיק סידור כלשהו, למשל לפי $|p|+q$.</div>` },
  questions: [
    { id: "C02-Q1",
      step: { type: "numeric",
        prompt: String.raw`בסידור $0,1,-1,2,-2,3,-3,\dots$ של $\mathbb{Z}$ (המקום הראשון הוא מקום $0$), באיזה מקום נמצא $-5$?`,
        answer: 10, tol: 0,
        explain: String.raw`$k>0$ נמצא במקום $2k-1$ ו-$-k$ במקום $2k$. לכן $-5$ במקום $10$.` },
      recap: String.raw`סידור של $\mathbb{Z}$: חיובי ושלילי לסירוגין.` },
    { id: "C02-Q2",
      step: { type: "numeric",
        prompt: String.raw`בסידור של $\mathbb{N}\times\mathbb{N}$ לפי האלכסונים $m+n=0,1,2,\dots$, כמה זוגות באים לפני האלכסון $m+n=4$?`,
        answer: 10, tol: 0,
        explain: String.raw`באלכסון $m+n=s$ יש $s+1$ זוגות. לפני $s=4$: $1+2+3+4=10$.` },
      recap: "כל אלכסון סופי, ולכן כל זוג מקבל מקום סופי." },
    { id: "C02-Q3",
      question: "איזו קבוצה אינה בת מנייה?",
      options: [
        { id: "a", value: String.raw`$\mathbb{R}$` },
        { id: "b", value: String.raw`$\mathbb{Q}$` },
        { id: "c", value: String.raw`$\mathbb{Z}\times\mathbb{Z}$` },
        { id: "d", value: String.raw`$\{x\in\mathbb{Z}\mid x<-5\}$` },
      ],
      correctId: "a",
      explanation: String.raw`$\mathbb{R}$ אינה בת מנייה (נראה זאת בהמשך באלכסון של קנטור). $\mathbb{Q}$ ו-$\mathbb{Z}\times\mathbb{Z}$ בנות מנייה דרך זוגות. $\{x<-5\}$ היא תת-קבוצה אינסופית של $\mathbb{Z}$.`,
      recap: String.raw`הטבעיים, השלמים, הרציונליים וזוגות שלהם: כולם בעוצמה $\aleph_0$.` },
    { id: "C02-Q4",
      question: String.raw`למה $|\{3,6,9,12,\dots\}|=|\mathbb{N}|$?`,
      options: [
        { id: "a", value: String.raw`$f(n)=3n+3$ היא התאמה חח"ע ועל מ-$\mathbb{N}$` },
        { id: "b", value: String.raw`כי היא מוכלת ב-$\mathbb{N}$` },
        { id: "c", value: String.raw`כי $f(n)=3n$ חח"ע מ-$\mathbb{N}$` },
        { id: "d", value: "כי שתיהן אינסופיות" },
      ],
      correctId: "a",
      explanation: String.raw`$3n+3$ מכסה בדיוק את $3,6,9,\dots$ (על) ואינה חוזרת על ערך (חח"ע). ההכלה נותנת רק $\le$. $f(n)=3n$ מגיעה גם ל-$0$ שאינו בקבוצה. "שתיהן אינסופיות" אינו נימוק: $\mathbb{R}$ אינסופית ועוצמתה גדולה יותר.`,
      recap: "שוויון עוצמה דורש התאמה מפורשת או שני אי-שוויונות." },
    { bankId: "20A-A-Q1e", recap: String.raw`תת-קבוצה אינסופית של $\mathbb{Z}$, ולכן $\aleph_0=|\mathbb{Q}|$.` },
  ],
});
