/* cardinality, level 4 - the continuum: intervals and the reals. ai-verified (tools/verify/needhelp/cardinality/check.py) */
COURSE_LEVEL("cardinality", {
  id: "C04", order: 4, icon: "📏", title: "עוצמת הרצף: קטעים והממשיים",
  goal: "אחרי השלב הזה אפשר להראות שקטע, איחוד קטעים או קרן הם בעוצמת הרצף בעזרת קטע פתוח שבתוכם וקבוצת הממשיים שמכילה אותם.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>העוצמה של $\mathbb{R}$ נקראת <b>עוצמת הרצף</b> ומסומנת $\mathfrak{c}$ (או $\aleph$). עובדה יסודית: $|(0,1)|=|\mathbb{R}|$. בשלב הבא נראה ש-$\mathbb{R}$ <b>אינה</b> בת מנייה, ולכן $\aleph_0<\mathfrak{c}$. עוד עובדה: איחוד של שתי קבוצות בנות מנייה (או סופיות) הוא לכל היותר בן מנייה.</p>
    <div class="lesson-rule">🔑 כל קטע פתוח $(a,b)$ עם $a<b$ שווה עוצמה ל-$(0,1)$ דרך $f(x)=a+(b-a)x$.<br>
    <b>סנדוויץ' לרצף:</b> אם $(a,b)\subseteq A\subseteq\mathbb{R}$ אז $|\mathbb{R}|=|(a,b)|\le|A|\le|\mathbb{R}|$, ולכן $|A|=\mathfrak{c}$.</div>
    <div class="lesson-ex">$A=(-\infty,2)\cup[3,8)$.<br>
    $(0,1)\subseteq A\subseteq\mathbb{R}$, ולכן $\mathfrak{c}=|(0,1)|\le|A|\le|\mathbb{R}|=\mathfrak{c}$, ו-$|A|=\mathfrak{c}$.<br>
    ולשני קטעים: $|(1,2]|=\mathfrak{c}=|[2,7)|$, ולכן הם שווי עוצמה, גם בלי נוסחה מפורשת.</div>
    <div class="lesson-trap">⚠️ $\mathbb{Q}\cap(0,1)$ אינה בעוצמת הרצף: היא מוכלת ב-$\mathbb{Q}$, ולכן בת מנייה. הסנדוויץ' לרצף דורש קטע <b>שלם</b> של ממשיים בתוך הקבוצה.</div>` },
  questions: [
    { id: "C04-Q1",
      question: "איזו קבוצה בעוצמת הרצף?",
      options: [
        { id: "a", value: String.raw`$[2,2.001]$` },
        { id: "b", value: String.raw`$\mathbb{Q}\cap[0,100]$` },
        { id: "c", value: String.raw`$\mathbb{Z}\times\mathbb{Q}$` },
        { id: "d", value: String.raw`$\{\frac1n\mid n\ge1\}$` },
      ],
      correctId: "a",
      explanation: String.raw`$[2,2.001]$ מכיל את הקטע הפתוח $(2,2.001)$ ומוכל ב-$\mathbb{R}$, ולכן עוצמתו $\mathfrak{c}$, כמה שלא יהיה קצר. שאר הקבוצות מוכלות בקבוצות בנות מנייה ($\mathbb{Q}$ או $\mathbb{Z}\times\mathbb{Q}$), ולכן בנות מנייה.`,
      recap: "אורך הקטע לא משנה: כל קטע לא מנוון בעוצמת הרצף." },
    { id: "C04-Q2",
      question: String.raw`איזו פונקציה היא התאמה חח"ע ועל מ-$(0,1)$ ל-$(-3,5)$?`,
      options: [
        { id: "a", value: String.raw`$f(x)=8x-3$` },
        { id: "b", value: String.raw`$f(x)=5x-3$` },
        { id: "c", value: String.raw`$f(x)=8x+3$` },
        { id: "d", value: String.raw`$f(x)=2x-3$` },
      ],
      correctId: "a",
      explanation: String.raw`$a+(b-a)x$ עם $a=-3$ ו-$b=5$: $-3+8x$. $5x-3$ מגיעה רק ל-$(-3,2)$. $8x+3$ מגיעה ל-$(3,11)$. $2x-3$ מגיעה ל-$(-3,-1)$.`,
      recap: String.raw`$(0,1)\to(a,b)$: $a+(b-a)x$.` },
    { id: "C04-Q3",
      step: { type: "order",
        prompt: String.raw`סדרו את ההוכחה ש-$|(-5,-2]\cup[-1,\infty)|=|\mathbb{R}|$.`,
        lines: [
          String.raw`נסמן $A=(-5,-2]\cup[-1,\infty)$.`,
          String.raw`$(0,1)\subseteq A$, ולכן $|(0,1)|\le|A|$.`,
          String.raw`בנוסף, $A\subseteq\mathbb{R}$, ולכן $|A|\le|\mathbb{R}|$.`,
          String.raw`$|\mathbb{R}|=|(0,1)|\le|A|\le|\mathbb{R}|$, ולפי קנטור-שרדר-ברנשטיין $|A|=|\mathbb{R}|$.`,
        ],
        explain: String.raw`מסמנים, קטע פתוח בפנים נותן חסם תחתון, ההכלה ב-$\mathbb{R}$ נותנת חסם עליון, ומסיימים במשפט.` },
      recap: String.raw`סנדוויץ' לרצף: קטע פתוח בפנים, $\mathbb{R}$ בחוץ.` },
    { id: "C04-Q4",
      question: String.raw`מה העוצמה של $\mathbb{R}-\mathbb{Q}$ (האי-רציונליים)?`,
      options: [
        { id: "a", value: String.raw`$\mathfrak{c}$, כי אחרת $\mathbb{R}$ הייתה איחוד של שתי קבוצות בנות מנייה` },
        { id: "b", value: String.raw`$\aleph_0$, כמו $\mathbb{Q}$` },
        { id: "c", value: "סופית" },
        { id: "d", value: String.raw`$\mathfrak{c}$, כי היא מכילה קטע פתוח` },
      ],
      correctId: "a",
      explanation: String.raw`איחוד של שתי קבוצות בנות מנייה הוא בן מנייה, ו-$\mathbb{R}$ אינה בת מנייה. לכן $\mathbb{R}-\mathbb{Q}$ אינסופית ולא בת מנייה, ועוצמתה $\mathfrak{c}$. היא **לא** מכילה אף קטע (בכל קטע יש רציונלי), ולכן הנימוק של הקטע שגוי.`,
      recap: "בכל קטע יש רציונלי; העוצמה של האי-רציונליים נובעת מטיעון האיחוד." },
    { bankId: "22A-A-Q4a", recap: String.raw`$(0,1)\subseteq A\subseteq\mathbb{R}$, ולכן $|A|=\mathfrak{c}$.` },
    { bankId: "20A-A-Q6b", recap: String.raw`כל אחד מהקטעים בסנדוויץ' בין קטע פתוח ל-$\mathbb{R}$, ולכן שניהם בעוצמה $|(0,1)|$.` },
  ],
});
