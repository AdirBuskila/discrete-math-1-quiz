/* logic, level 1 - propositions and connectives. ai-verified (tools/verify/needhelp/logic/check.py) */
COURSE_LEVEL("logic", {
  id: "C01", order: 1, icon: "🧠", title: "פסוקים וקשרים לוגיים",
  goal: "אחרי השלב הזה אפשר לזהות פסוק, להבחין בין פסוק אטומי לפסוק מורכב ולחשב את ערך האמת של קשר לוגי.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p><b>פסוק</b> הוא משפט שיש לו ערך אמת אחד: אמת או שקר. "$7$ הוא מספר ראשוני" הוא פסוק (אמת), וגם "$2+2=5$" הוא פסוק (שקר). שאלה ("מה השעה?") או פקודה ("סגרו את הדלת") אינן פסוקים, וגם "$x>3$" אינו פסוק כל עוד לא ידוע מהו $x$.</p>
    <p><b>פסוק אטומי</b> הוא פסוק בסיסי שאי אפשר לפרק. <b>פסוק מורכב</b> בונים מפסוקים אטומיים בעזרת קשרים לוגיים:</p>
    <table>
      <tr><th>קשר</th><th>סימן</th><th>אמת בדיוק כאשר</th></tr>
      <tr><td>שלילה</td><td>$\neg p$</td><td>$p$ שקר</td></tr>
      <tr><td>וגם</td><td>$p\wedge q$</td><td>שניהם אמת</td></tr>
      <tr><td>או</td><td>$p\vee q$</td><td>לפחות אחד אמת</td></tr>
      <tr><td>גרירה</td><td>$p\to q$</td><td>לא ייתכן ש-$p$ אמת ו-$q$ שקר</td></tr>
      <tr><td>אם ורק אם</td><td>$p\leftrightarrow q$</td><td>לשניהם אותו ערך</td></tr>
    </table>
    <div class="lesson-rule">🔑 הגרירה $p\to q$ שקרית רק במקרה אחד: הנחה אמיתית ומסקנה שקרית. כשההנחה $p$ שקרית, הגרירה אמת תמיד.</div>
    <div class="lesson-ex">$p$: "$4$ זוגי" (אמת), $q$: "$4>9$" (שקר).<br>
    $p\wedge q$ שקר, $p\vee q$ אמת, $p\to q$ שקר (הנחה אמת ומסקנה שקר), $q\to p$ אמת (הנחה שקר), $p\leftrightarrow q$ שקר.</div>
    <div class="lesson-trap">⚠️ "או" במתמטיקה הוא או כולל: $p\vee q$ אמת גם כששניהם אמת. ו"אם $p$ אז $q$" לא אומר דבר על המקרה ש-$p$ שקר.</div>` },
  questions: [
    { id: "C01-Q1",
      question: "איזה מהבאים הוא פסוק?",
      options: [
        { id: "a", value: String.raw`"$15$ מתחלק ב-$4$"` },
        { id: "b", value: String.raw`"האם $15$ ראשוני?"` },
        { id: "c", value: String.raw`"$x+1=5$"` },
        { id: "d", value: "\"חשבו את 15 בריבוע\"" },
      ],
      correctId: "a",
      explanation: String.raw`"$15$ מתחלק ב-$4$" הוא משפט שערכו שקר, ולכן הוא פסוק. שאלה ופקודה אינן פסוקים, ו-$x+1=5$ תלוי בערך של $x$, כך שאין לו ערך אמת קבוע.`,
      recap: "פסוק = משפט שהוא אמת או שקר. פסוק שקרי הוא עדיין פסוק." },
    { id: "C01-Q2",
      question: String.raw`$p$ שקר ו-$q$ שקר. מה ערך האמת של $p\to q$?`,
      options: [
        { id: "a", value: "אמת" },
        { id: "b", value: "שקר" },
        { id: "c", value: "אין לו ערך אמת" },
      ],
      correctId: "a",
      explanation: String.raw`גרירה שקרית רק כשההנחה אמת והמסקנה שקר. כאן ההנחה $p$ שקר, ולכן $p\to q$ אמת.`,
      recap: String.raw`הנחה שקרית: $p\to q$ אמת תמיד.` },
    { id: "C01-Q3",
      question: String.raw`$p$ אמת, $q$ שקר ו-$r$ אמת. איזה מהפסוקים הבאים הוא שקר?`,
      options: [
        { id: "a", value: String.raw`$p\vee q$` },
        { id: "b", value: String.raw`$q\to r$` },
        { id: "c", value: String.raw`$r\to q$` },
        { id: "d", value: String.raw`$\neg q\wedge r$` },
      ],
      correctId: "c",
      explanation: String.raw`$r\to q$ היא גרירה מאמת לשקר, ולכן שקר. $p\vee q$ אמת כי $p$ אמת. $q\to r$ אמת כי ההנחה $q$ שקר. $\neg q\wedge r$ אמת כי $\neg q$ אמת וגם $r$ אמת.`,
      recap: "מחשבים כל קשר לפי הטבלה. גרירה שקרית רק מאמת לשקר." },
    { id: "C01-Q4",
      step: { type: "numeric",
        prompt: String.raw`בכמה מתוך ארבע ההשמות של ערכי אמת ל-$p$ ול-$q$ הפסוק $p\leftrightarrow q$ אמת?`,
        answer: 2, tol: 0,
        explain: String.raw`$p\leftrightarrow q$ אמת כשלשניהם אותו ערך: אמת-אמת או שקר-שקר. אלה 2 השמות מתוך 4.` },
      recap: String.raw`$p\leftrightarrow q$ אמת כשלשני הפסוקים אותו ערך.` },
    { bankId: "19A-B-Q1a", recap: "פסוק מורכב = פסוקים אטומיים שמחוברים בקשרים לוגיים." },
  ],
});
