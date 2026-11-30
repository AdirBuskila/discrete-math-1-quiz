/* functions, level 5 - composition. ai-verified (tools/verify/needhelp/functions/check.py) */
COURSE_LEVEL("functions", {
  id: "C05", order: 5, icon: "🔗", title: "הרכבת פונקציות",
  goal: "אחרי השלב הזה אפשר לחשב הרכבה בסדר הנכון ולהסיק מהרכבה חד-חד-ערכית או על משהו על הפונקציות שמרכיבות אותה.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>אם $f:A\to B$ וגם $g:B\to C$, ההרכבה $g\circ f:A\to C$ מוגדרת $(g\circ f)(x)=g(f(x))$: <b>קודם $f$ ואחר כך $g$</b>, מימין לשמאל.</p>
    <div class="lesson-ex">$f(x)=x+1$ וגם $g(x)=x^2$ על $\mathbb{R}$.<br>
    $(g\circ f)(x)=g(x+1)=(x+1)^2$ ואילו $(f\circ g)(x)=f(x^2)=x^2+1$.<br>
    ב-$x=1$: $(g\circ f)(1)=4$ אבל $(f\circ g)(1)=2$. ההרכבה אינה חילופית.</div>
    <div class="lesson-rule">🔑 הרכבה של חח"ע היא חח"ע, והרכבה של על היא על.<br>
    אם $g\circ f$ חח"ע אז $f$ חח"ע (הפנימית).<br>
    אם $g\circ f$ על אז $g$ על (החיצונית).<br>
    אם $f$ הפיכה אז $f^{-1}\circ f$ היא הזהות על $A$, ו-$(g\circ f)^{-1}=f^{-1}\circ g^{-1}$.</div>
    <p>למה $f$ חח"ע? אם $f(x_1)=f(x_2)$ אז $g(f(x_1))=g(f(x_2))$, ומכך ש-$g\circ f$ חח"ע נובע $x_1=x_2$.</p>
    <div class="lesson-trap">⚠️ אם $g\circ f$ חח"ע, $g$ לא חייבת להיות חח"ע. דוגמה: $f:\{1\}\to\{1,2\}$ עם $f(1)=1$, ו-$g:\{1,2\}\to\{1\}$ הקבועה. $g\circ f$ חח"ע (תחום של איבר אחד), אבל $g$ לא.</div>` },
  questions: [
    { id: "C05-Q1",
      step: { type: "numeric",
        prompt: String.raw`$f(x)=2x+3$ וגם $g(x)=x^2-1$ על $\mathbb{R}$. חשבו את $(g\circ f)(2)$.`,
        answer: 48, tol: 0,
        explain: String.raw`קודם $f(2)=7$, ואז $g(7)=49-1=48$.` },
      recap: String.raw`$(g\circ f)(x)=g(f(x))$: הפנימית קודם.` },
    { id: "C05-Q2",
      step: { type: "numeric",
        prompt: String.raw`$f(x)=2x+3$ וגם $g(x)=x^2-1$ על $\mathbb{R}$. חשבו את $(f\circ g)(2)$.`,
        answer: 9, tol: 0,
        explain: String.raw`קודם $g(2)=3$, ואז $f(3)=9$. שונה מ-$(g\circ f)(2)=48$.` },
      recap: String.raw`$f\circ g\ne g\circ f$ בדרך כלל.` },
    { id: "C05-Q3",
      question: String.raw`$f:A\to B$ וגם $g:B\to C$, וידוע ש-$g\circ f$ חד-חד-ערכית. מה בהכרח נכון?`,
      options: [
        { id: "a", value: String.raw`$f$ חד-חד-ערכית` },
        { id: "b", value: String.raw`$g$ חד-חד-ערכית` },
        { id: "c", value: String.raw`$f$ על` },
        { id: "d", value: String.raw`$g$ על` },
      ],
      correctId: "a",
      explanation: String.raw`אם $f(x_1)=f(x_2)$ אז $(g\circ f)(x_1)=(g\circ f)(x_2)$ ולכן $x_1=x_2$. הדוגמה $f:\{1\}\to\{1,2\}$ עם $f(1)=1$ ו-$g:\{1,2\}\to\{1,2\}$ עם $g(1)=g(2)=1$ מראה ש-$g\circ f$ חח"ע, אבל $g$ אינה חח"ע, $f$ אינה על ו-$g$ אינה על.`,
      recap: "מהרכבה חח\"ע: הפנימית חח\"ע." },
    { id: "C05-Q4",
      question: String.raw`$f:A\to B$ וגם $g:B\to C$, וידוע ש-$g\circ f$ על. מה בהכרח נכון?`,
      options: [
        { id: "a", value: String.raw`$g$ על` },
        { id: "b", value: String.raw`$f$ על` },
        { id: "c", value: String.raw`$f$ חד-חד-ערכית` },
        { id: "d", value: String.raw`$g$ חד-חד-ערכית` },
      ],
      correctId: "a",
      explanation: String.raw`לכל $c\in C$ יש $a$ עם $g(f(a))=c$, ולכן $f(a)$ הוא מקור של $c$ תחת $g$. הדוגמה $f:\{1\}\to\{1,2\}$ עם $f(1)=1$ ו-$g:\{1,2\}\to\{1\}$ הקבועה: $g\circ f$ על, אבל $f$ אינה על ו-$g$ אינה חח"ע. ועם $f:\{1,2\}\to\{1\}$ ו-$g:\{1\}\to\{1\}$, ההרכבה על אבל $f$ אינה חח"ע.`,
      recap: "מהרכבה על: החיצונית על." },
    { id: "C05-Q5",
      question: String.raw`$f(x)=x+5$ וגם $g(x)=3x$ על $\mathbb{R}$. מהי $(g\circ f)^{-1}(y)$?`,
      options: [
        { id: "a", value: String.raw`$\frac{y}{3}-5$` },
        { id: "b", value: String.raw`$\frac{y-5}{3}$` },
        { id: "c", value: String.raw`$3y+5$` },
        { id: "d", value: String.raw`$3(y+5)$` },
      ],
      correctId: "a",
      explanation: String.raw`$(g\circ f)(x)=3(x+5)$. ההפוכה היא $f^{-1}\circ g^{-1}$: קודם מחלקים ב-$3$ ואז מחסירים $5$, כלומר $\frac{y}{3}-5$. בדיקה: $3(\frac{y}{3}-5+5)=y$. $\frac{y-5}{3}$ היא ההפוכה של $f\circ g$. שתי האחרונות אינן הופכות דבר.`,
      recap: String.raw`$(g\circ f)^{-1}=f^{-1}\circ g^{-1}$: מבטלים בסדר הפוך.` },
  ],
});
