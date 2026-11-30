/* cardinality, level 3 - the sandwich argument (Cantor-Schroeder-Bernstein) for countable sets. ai-verified (tools/verify/needhelp/cardinality/check.py) */
COURSE_LEVEL("cardinality", {
  id: "C03", order: 3, icon: "🥪", title: "סנדוויץ': קנטור-שרדר-ברנשטיין",
  goal: "אחרי השלב הזה אפשר להראות שקבוצה של רציונליים או שלמים היא בת מנייה בעזרת תת-קבוצה אינסופית מפורשת וקבוצה בת מנייה שמכילה אותה.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>למצוא התאמה חח"ע ועל מפורשת זה לפעמים קשה. המשפט של <b>קנטור-שרדר-ברנשטיין</b> חוסך אותה:</p>
    <div class="lesson-rule">🔑 אם $|A|\le|B|$ וגם $|B|\le|A|$ אז $|A|=|B|$.<br>
    <b>מתכון "סנדוויץ'" ל-$\aleph_0$:</b> מוצאים תת-קבוצה אינסופית מפורשת $C\subseteq A$ שהיא בת מנייה, ומראים $A\subseteq\mathbb{Q}$ (או קבוצה בת מנייה אחרת). אז<br>
    $|\mathbb{N}|=|C|\le|A|\le|\mathbb{Q}|=|\mathbb{N}|$, ולכן $|A|=\aleph_0$.</div>
    <div class="lesson-ex">$A=\mathbb{Q}\cap(3,4)$.<br>
    $C=\{3+\frac1n\mid n\ge2\}\subseteq A$, והיא בת מנייה ($n\mapsto3+\frac1n$ חח"ע).<br>
    $A\subseteq\mathbb{Q}$. לכן $\aleph_0=|C|\le|A|\le|\mathbb{Q}|=\aleph_0$.</div>
    <div class="lesson-trap">⚠️ התת-קבוצה $C$ חייבת להיות <b>בתוך</b> $A$: ב-$\mathbb{Q}\cap(3,4)$ הקבוצה $\{3+\frac1n\mid n\ge1\}$ כוללת את $4$, שאינו בקטע הפתוח. ולכן מתחילים מ-$n\ge2$.</div>` },
  questions: [
    { id: "C03-Q1",
      question: String.raw`איזו קבוצה מתאימה כ-$C$ (תת-קבוצה אינסופית) בהוכחה ש-$|\mathbb{Q}\cap(5,6)|=\aleph_0$?`,
      options: [
        { id: "a", value: String.raw`$\{5+\frac1n\mid n\ge2\}$` },
        { id: "b", value: String.raw`$\{5+\frac1n\mid n\ge1\}$` },
        { id: "c", value: String.raw`$\{5+n\mid n\ge1\}$` },
        { id: "d", value: String.raw`$\{5,6\}$` },
      ],
      correctId: "a",
      explanation: String.raw`$5+\frac1n$ עם $n\ge2$ נמצאים ב-$(5,5.5]$ ורציונליים, ויש אינסוף מהם. עם $n\ge1$ נכלל $6$, שאינו בקטע הפתוח. $5+n$ יוצא מהקטע. $\{5,6\}$ סופית ומחוץ לקטע.`,
      recap: "התת-קבוצה צריכה להיות אינסופית ובתוך הקבוצה." },
    { id: "C03-Q2",
      step: { type: "order",
        prompt: String.raw`סדרו את ההוכחה ש-$|\mathbb{Q}\cap[0,1]|=|\mathbb{Z}|$.`,
        lines: [
          String.raw`$\mathbb{Q}\cap[0,1]\subseteq\mathbb{Q}$, ולכן $|\mathbb{Q}\cap[0,1]|\le|\mathbb{Q}|$.`,
          String.raw`בנוסף, $C=\{\frac1n\mid n\ge1\}\subseteq\mathbb{Q}\cap[0,1]$ ו-$|C|=|\mathbb{N}|$.`,
          String.raw`לכן $|\mathbb{N}|=|C|\le|\mathbb{Q}\cap[0,1]|\le|\mathbb{Q}|=|\mathbb{N}|$.`,
          String.raw`לפי קנטור-שרדר-ברנשטיין $|\mathbb{Q}\cap[0,1]|=|\mathbb{N}|=|\mathbb{Z}|$.`,
        ],
        explain: "חסם עליון מההכלה, חסם תחתון מתת-קבוצה אינסופית, ואז קנטור-שרדר-ברנשטיין." },
      recap: "סנדוויץ': חסם עליון, חסם תחתון, משפט." },
    { id: "C03-Q3",
      question: String.raw`מה העוצמה של $\{x\in\mathbb{Z}\mid x>100\}\cup\{\frac12\}$?`,
      options: [
        { id: "a", value: String.raw`$\aleph_0$` },
        { id: "b", value: "סופית" },
        { id: "c", value: String.raw`עוצמת הרצף $|\mathbb{R}|$` },
        { id: "d", value: String.raw`גדולה מ-$|\mathbb{R}|$` },
      ],
      correctId: "a",
      explanation: String.raw`הקבוצה מוכלת ב-$\mathbb{Q}$ ומכילה את הקבוצה האינסופית $\{101,102,\dots\}$, ולכן בעוצמה $\aleph_0$. היא אינסופית, ולכן לא סופית. כל תת-קבוצה של $\mathbb{Q}$ היא לכל היותר בת מנייה.`,
      recap: String.raw`אינסופית ומוכלת ב-$\mathbb{Q}$: בדיוק $\aleph_0$.` },
    { id: "C03-Q4",
      question: String.raw`רוצים להראות $|A|\le|B|$. מה מספיק?`,
      options: [
        { id: "a", value: String.raw`פונקציה חח"ע $f:A\to B$` },
        { id: "b", value: String.raw`פונקציה על $f:A\to B$` },
        { id: "c", value: String.raw`פונקציה חח"ע $f:B\to A$` },
        { id: "d", value: String.raw`ש-$A$ ו-$B$ אינסופיות` },
      ],
      correctId: "a",
      explanation: String.raw`זו ההגדרה של $|A|\le|B|$: שיכון חח"ע של $A$ בתוך $B$. פונקציה על מ-$A$ ל-$B$ מראה דווקא ש-$B$ "לא גדולה" מ-$A$. חח"ע מ-$B$ ל-$A$ נותנת $|B|\le|A|$. אינסופיות לבדה לא משווה עוצמות.`,
      recap: String.raw`$|A|\le|B|$ = יש חח"ע מ-$A$ ל-$B$.` },
    { bankId: "22A-B-Q4a", recap: String.raw`$\{3+\frac1{2^n}\}\subseteq S\subseteq\mathbb{Q}$, ולכן $|S|=\aleph_0$.` },
    { bankId: "26A-A-Q5c", recap: String.raw`$\mathbb{Z}\cap\mathbb{R}=\mathbb{Z}$, ו-$\mathbb{Q}\cap[1,2)$ בסנדוויץ' בין $\{1+\frac1n\}$ ל-$\mathbb{Q}$.` },
  ],
});
