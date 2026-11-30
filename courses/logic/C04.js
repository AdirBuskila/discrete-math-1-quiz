/* logic, level 4 - DNF and CNF from a truth table. ai-verified (tools/verify/needhelp/logic/check.py) */
COURSE_LEVEL("logic", {
  id: "C04", order: 4, icon: "🧱", title: "צורות נורמליות: DNF ו-CNF",
  goal: "אחרי השלב הזה אפשר לכתוב צורת DNF וצורת CNF של פסוק מתוך טבלת האמת שלו.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p><b>ליטרל</b> הוא משתנה או שלילה של משתנה: $p$ או $\neg p$.</p>
    <div class="lesson-rule">🔑 <b>DNF</b> (צורה נורמלית דיסיונקטיבית): "או" של איברים, כשכל איבר הוא "וגם" של ליטרלים. מטבלת אמת: לכל שורה שבה הפסוק <b>אמת</b> כותבים "וגם" שמתאר את השורה, ומחברים את כולם ב"או".<br>
    <b>CNF</b> (צורה נורמלית קוניונקטיבית): "וגם" של פסוקיות, כשכל פסוקית היא "או" של ליטרלים. מטבלת אמת: לכל שורה שבה הפסוק <b>שקר</b> כותבים פסוקית ששקרית בדיוק בשורה הזו, ומחברים את כולן ב"וגם".</div>
    <div class="lesson-ex">$S=p\to q$ שקר רק בשורה $p=T$ ו-$q=F$, ואמת בשלוש השורות האחרות.<br>
    <b>DNF:</b> שלוש שורות האמת הן $(T,T)$ ואז $(F,T)$ ואז $(F,F)$, ולכן $S\equiv(p\wedge q)\vee(\neg p\wedge q)\vee(\neg p\wedge\neg q)$.<br>
    <b>CNF:</b> שורת השקר היחידה $p=T$ ו-$q=F$. הפסוקית ששקרית בדיוק בה הופכת כל ערך: $\neg p\vee q$. לכן $S\equiv\neg p\vee q$.</div>
    <p>כלל ההפיכה: ב-DNF משתנה שערכו $T$ בשורה נכתב כמו שהוא, ומשתנה שערכו $F$ נכתב עם שלילה. ב-CNF להפך: $T$ נכתב עם שלילה ו-$F$ בלי.</p>
    <div class="lesson-trap">⚠️ מספר האיברים ב-DNF שווה למספר שורות האמת, ומספר הפסוקיות ב-CNF שווה למספר שורות השקר. טעות נפוצה היא לבנות CNF משורות האמת.</div>` },
  questions: [
    { id: "C04-Q1",
      question: String.raw`איזה מהפסוקים הבאים כתוב בצורת CNF?`,
      options: [
        { id: "a", value: String.raw`$(p\vee\neg q)\wedge(\neg p\vee r)$` },
        { id: "b", value: String.raw`$(p\wedge\neg q)\vee(\neg p\wedge r)$` },
        { id: "c", value: String.raw`$\neg(p\vee q)\wedge r$` },
        { id: "d", value: String.raw`$(p\to q)\wedge r$` },
      ],
      correctId: "a",
      explanation: String.raw`$(p\vee\neg q)\wedge(\neg p\vee r)$ הוא "וגם" של פסוקיות "או" של ליטרלים: זו CNF. $(p\wedge\neg q)\vee(\neg p\wedge r)$ היא DNF. ב-$\neg(p\vee q)\wedge r$ השלילה חלה על סוגריים ולא על משתנה. ב-$(p\to q)\wedge r$ מופיע הקשר $\to$, שאינו מותר בצורה נורמלית.`,
      recap: "CNF = וגם של פסוקיות, ובכל פסוקית רק או בין ליטרלים." },
    { id: "C04-Q2",
      step: { type: "numeric",
        prompt: String.raw`כמה איברים ("וגם" של שלושה ליטרלים) יהיו בצורת ה-DNF של $(p\vee q)\wedge\neg r$ שבונים מטבלת האמת?`,
        answer: 3, tol: 0,
        explain: String.raw`הפסוק אמת כש-$r$ שקר ו-$p\vee q$ אמת: 3 שורות ($p,q$ שווים ל-$TT$ או $TF$ או $FT$). כל שורת אמת נותנת איבר אחד.` },
      recap: "מספר איברי DNF = מספר שורות האמת." },
    { id: "C04-Q3",
      question: String.raw`הפסוק $S$ שקר בשורה $p=T,\ q=F,\ r=T$ ובה בלבד. איזו פסוקית נכנסת לצורת ה-CNF שלו?`,
      options: [
        { id: "a", value: String.raw`$\neg p\vee q\vee\neg r$` },
        { id: "b", value: String.raw`$p\wedge\neg q\wedge r$` },
        { id: "c", value: String.raw`$p\vee\neg q\vee r$` },
        { id: "d", value: String.raw`$\neg p\wedge q\wedge\neg r$` },
      ],
      correctId: "a",
      explanation: String.raw`פסוקית CNF צריכה להיות שקר בדיוק בשורה הזו, ולכן הופכים כל ערך: $p=T$ נותן $\neg p$, $q=F$ נותן $q$, $r=T$ נותן $\neg r$. $p\vee\neg q\vee r$ שקר בשורה ההפוכה. $p\wedge\neg q\wedge r$ הוא איבר DNF של השורה, ו-$\neg p\wedge q\wedge\neg r$ אינו פסוקית "או".`,
      recap: "פסוקית CNF לשורת שקר: הופכים כל ערך ומחברים ב\"או\"." },
    { id: "C04-Q4",
      question: String.raw`מהי צורת ה-DNF של $p\leftrightarrow q$?`,
      options: [
        { id: "a", value: String.raw`$(p\wedge q)\vee(\neg p\wedge\neg q)$` },
        { id: "b", value: String.raw`$(p\wedge\neg q)\vee(\neg p\wedge q)$` },
        { id: "c", value: String.raw`$(p\vee q)\wedge(\neg p\vee\neg q)$` },
        { id: "d", value: String.raw`$(\neg p\vee q)\wedge(p\vee\neg q)$` },
      ],
      correctId: "a",
      explanation: String.raw`$p\leftrightarrow q$ אמת בשורות $TT$ ו-$FF$, ולכן ה-DNF היא $(p\wedge q)\vee(\neg p\wedge\neg q)$. $(p\wedge\neg q)\vee(\neg p\wedge q)$ מתארת את שורות השקר (זה ה"או מוציא"). $(\neg p\vee q)\wedge(p\vee\neg q)$ שקולה ל-$p\leftrightarrow q$ אבל היא CNF ולא DNF. $(p\vee q)\wedge(\neg p\vee\neg q)$ היא CNF של ה"או מוציא".`,
      recap: "DNF: איבר לכל שורת אמת." },
    { bankId: "19A-A-Q1f", recap: "שלוש שורות אמת, ולכן שלושה איברים ב-DNF. בודקים כל שורה בזהירות: $T\\to T$ הוא אמת." },
    { bankId: "25A-B-Q1a", recap: "שלוש שורות שקר, ולכן שלוש פסוקיות ב-CNF, כל אחת הופכת את ערכי השורה." },
  ],
});
