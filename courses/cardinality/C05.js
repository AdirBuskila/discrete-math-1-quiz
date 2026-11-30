/* cardinality, level 5 - Cantor's diagonal argument and Cantor's theorem. ai-verified (tools/verify/needhelp/cardinality/check.py) */
COURSE_LEVEL("cardinality", {
  id: "C05", order: 5, icon: "↘️", title: "האלכסון של קנטור ומשפט קנטור",
  goal: String.raw`אחרי השלב הזה אפשר להסביר למה הממשיים אינם בני מנייה, להשתמש ב-$|P(A)|>|A|$ ולהפריך שוויון עוצמה בין קבוצה בת מנייה לקבוצה בעוצמת הרצף.`,
  source: "ai-verified",
  lesson: { html: String.raw`
    <h3>האלכסון של קנטור: $(0,1)$ אינה בת מנייה</h3>
    <p>נניח בשלילה שיש רשימה $x_0,x_1,x_2,\dots$ של כל המספרים ב-$(0,1)$, כל אחד בפיתוח עשרוני. בונים מספר $y=0.d_0d_1d_2\dots$ שבו הספרה $d_n$ שונה מהספרה ה-$n$ של $x_n$ (ושונה מ-$0$ ומ-$9$, כדי להימנע מכפל ייצוג). אז $y\ne x_n$ לכל $n$, כי הם נבדלים בספרה ה-$n$. סתירה: $y$ לא ברשימה.</p>
    <div class="lesson-rule">🔑 <b>משפט קנטור:</b> לכל קבוצה $A$ מתקיים $|A|<|P(A)|$.<br>
    הרעיון: לכל $f:A\to P(A)$ הקבוצה $D=\{a\in A\mid a\notin f(a)\}$ אינה בתמונה של $f$, ולכן אין $f$ על.<br>
    מכאן שרשרת אינסופית: $|\mathbb{N}|<|P(\mathbb{N})|<|P(P(\mathbb{N}))|<\dots$, ו-$|P(\mathbb{N})|=\mathfrak{c}$.</div>
    <div class="lesson-ex">להפרכת $|\mathbb{Q}\cap(-1,1)|=|\mathbb{R}|$: אגף שמאל מוכל ב-$\mathbb{Q}$, ולכן $|\mathbb{Q}\cap(-1,1)|\le\aleph_0<\mathfrak{c}=|\mathbb{R}|$.</div>
    <div class="lesson-trap">⚠️ ב-$D$ אין שום "איבר שחסר ברשימה" מלבד מה שהבנייה מבטיחה: אם $D=f(a_0)$, אז $a_0\in D$ אם ורק אם $a_0\notin f(a_0)=D$, וזו הסתירה.</div>` },
  questions: [
    { id: "C05-Q1",
      question: String.raw`ברשימה של מספרים מ-$(0,1)$, הספרות האלכסוניות (הספרה ה-$n$ של $x_n$) של שלושת המספרים הראשונים הן $3$ ואחריה $7$ ואחריה $1$. בונים $d_n=5$ אם הספרה האלכסונית אינה $5$, ו-$d_n=4$ אחרת. מהן שלוש הספרות הראשונות של $y$?`,
      options: [
        { id: "a", value: String.raw`$0.555\dots$` },
        { id: "b", value: String.raw`$0.371\dots$` },
        { id: "c", value: String.raw`$0.444\dots$` },
        { id: "d", value: String.raw`$0.482\dots$` },
      ],
      correctId: "a",
      explanation: String.raw`אף אחת מהספרות $3$, $7$ ו-$1$ אינה $5$, ולכן כל $d_n=5$. $0.371$ הוא בדיוק האלכסון, ו-$y$ חייב להיות שונה ממנו בכל מקום. $4$ נבחר רק כשהספרה האלכסונית היא $5$. $0.482$ לא נבנה לפי הכלל.`,
      recap: String.raw`האלכסון: משנים את הספרה ה-$n$ של המספר ה-$n$.` },
    { id: "C05-Q2",
      step: { type: "numeric",
        prompt: String.raw`$A=\{1,2,3\}$ ו-$f:A\to P(A)$ מוגדרת $f(1)=\{1,2\}$ וגם $f(2)=\varnothing$ וגם $f(3)=\{1,3\}$. כמה איברים יש ב-$D=\{a\in A\mid a\notin f(a)\}$?`,
        answer: 1, tol: 0,
        explain: String.raw`$1\in f(1)$ ולכן $1\notin D$. $2\notin f(2)=\varnothing$ ולכן $2\in D$. $3\in f(3)$ ולכן $3\notin D$. $D=\{2\}$, ואכן $\{2\}$ שונה מכל אחת מהקבוצות $f(a)$.` },
      recap: String.raw`$D$ נבדלת מכל $f(a)$ באיבר $a$ עצמו.` },
    { id: "C05-Q3",
      question: "איזו טענה נכונה?",
      options: [
        { id: "a", value: String.raw`$|\mathbb{N}|<|P(\mathbb{N})|$` },
        { id: "b", value: String.raw`$|P(\mathbb{N})|=|\mathbb{N}|$ כי שתיהן אינסופיות` },
        { id: "c", value: String.raw`$|\mathbb{Q}|=|\mathbb{R}|$` },
        { id: "d", value: String.raw`$|\mathbb{R}|<|(0,1)|$` },
      ],
      correctId: "a",
      explanation: String.raw`משפט קנטור. $|P(\mathbb{N})|=\mathfrak{c}>\aleph_0$. $\mathbb{Q}$ בת מנייה ו-$\mathbb{R}$ לא. $|(0,1)|=|\mathbb{R}|$.`,
      recap: String.raw`$|A|<|P(A)|$ לכל קבוצה.` },
    { id: "C05-Q4",
      question: String.raw`הוכיחו או הפריכו: $|\mathbb{Q}\cap[0,1]|=|[0,1]|$.`,
      options: [
        { id: "a", value: String.raw`שקרי: אגף שמאל בן מנייה ו-$[0,1]$ בעוצמת הרצף` },
        { id: "b", value: "נכון: שתיהן קבוצות אינסופיות באותו קטע" },
        { id: "c", value: String.raw`נכון: $\mathbb{Q}$ צפופה בממשיים` },
        { id: "d", value: String.raw`שקרי: $\mathbb{Q}\cap[0,1]$ סופית` },
      ],
      correctId: "a",
      explanation: String.raw`$\mathbb{Q}\cap[0,1]\subseteq\mathbb{Q}$, ולכן עוצמתה $\aleph_0$, ואילו $|[0,1]|=\mathfrak{c}>\aleph_0$. צפיפות ואינסופיות אינן שוויון עוצמה. והקבוצה אינסופית ($\frac1n$ לכל $n$), לא סופית.`,
      recap: String.raw`בת מנייה מול רצף: $\aleph_0<\mathfrak{c}$.` },
    { bankId: "18B-A-Q1b", recap: String.raw`$|\mathbb{Q}\cap(-1,1)|\le|\mathbb{Q}|<|\mathbb{R}|$. בסעיף השני: $a\in A-B$ ו-$b\in B-A$ נותנים סתירה.` },
  ],
});
