/* logic, level 3 - logical equivalence and the standard laws. ai-verified (tools/verify/needhelp/logic/check.py) */
COURSE_LEVEL("logic", {
  id: "C03", order: 3, icon: "⚖️", title: "שקילות לוגית וחוקי דה-מורגן",
  goal: "אחרי השלב הזה אפשר לבדוק שקילות לוגית בטבלת אמת ולפשט פסוקים בעזרת חוקי דה-מורגן, הפילוג והגרירה.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>שני פסוקים $A$ ו-$B$ <b>שקולים לוגית</b>, וכותבים $A\equiv B$, אם יש להם אותה טבלת אמת: בכל השמה הם מקבלים אותו ערך. במילים אחרות, $A\leftrightarrow B$ הוא טאוטולוגיה.</p>
    <div class="lesson-rule">🔑 שקילויות שכדאי לזכור:<br>
    <b>גרירה:</b> $p\to q\equiv\neg p\vee q$<br>
    <b>שלילת גרירה:</b> $\neg(p\to q)\equiv p\wedge\neg q$<br>
    <b>דה-מורגן:</b> $\neg(p\wedge q)\equiv\neg p\vee\neg q$ וגם $\neg(p\vee q)\equiv\neg p\wedge\neg q$<br>
    <b>פילוג:</b> $p\wedge(q\vee r)\equiv(p\wedge q)\vee(p\wedge r)$ וגם $p\vee(q\wedge r)\equiv(p\vee q)\wedge(p\vee r)$<br>
    <b>קונטרה-פוזיטיב:</b> $p\to q\equiv\neg q\to\neg p$</div>
    <div class="lesson-ex">נראה ש-$(p\wedge q)\to r\equiv p\to(q\to r)$ בלי טבלה:<br>
    $(p\wedge q)\to r\equiv\neg(p\wedge q)\vee r\equiv\neg p\vee\neg q\vee r$.<br>
    $p\to(q\to r)\equiv\neg p\vee(\neg q\vee r)\equiv\neg p\vee\neg q\vee r$.<br>
    שני הצדדים הגיעו לאותו פסוק, ולכן הם שקולים.</div>
    <p>בבחינה מבקשים לרוב לבדוק שקילות <b>בטבלת אמת</b>: בונים עמודה לכל צד ומשווים שורה-שורה. אם יש שורה אחת שבה הערכים שונים, הפסוקים אינם שקולים, וזו גם הדוגמה הנגדית.</p>
    <div class="lesson-trap">⚠️ $p\to q$ אינו שקול להיפוך שלו $q\to p$. בשורה $p$ שקר ו-$q$ אמת הראשון אמת והשני שקר. רק הקונטרה-פוזיטיב $\neg q\to\neg p$ שקול לו.</div>` },
  questions: [
    { id: "C03-Q1",
      question: String.raw`איזה פסוק שקול ל-$\neg(p\to q)$?`,
      options: [
        { id: "a", value: String.raw`$p\wedge\neg q$` },
        { id: "b", value: String.raw`$\neg p\to\neg q$` },
        { id: "c", value: String.raw`$\neg p\vee q$` },
        { id: "d", value: String.raw`$\neg p\wedge q$` },
      ],
      correctId: "a",
      explanation: String.raw`$\neg(p\to q)\equiv\neg(\neg p\vee q)\equiv p\wedge\neg q$ לפי דה-מורגן. $\neg p\vee q$ שקול ל-$p\to q$ עצמו, לא לשלילה שלו. $\neg p\to\neg q$ ו-$\neg p\wedge q$ שונים בשורה $p$ אמת ו-$q$ שקר: שם $\neg(p\to q)$ אמת ושניהם שקר.`,
      recap: String.raw`שלילת גרירה: ההנחה אמת והמסקנה שקר, $p\wedge\neg q$.` },
    { id: "C03-Q2",
      question: String.raw`איזה פסוק שקול ל-$\neg(p\vee\neg q)$?`,
      options: [
        { id: "a", value: String.raw`$\neg p\wedge q$` },
        { id: "b", value: String.raw`$\neg p\vee q$` },
        { id: "c", value: String.raw`$\neg p\wedge\neg q$` },
        { id: "d", value: String.raw`$p\wedge\neg q$` },
      ],
      correctId: "a",
      explanation: String.raw`דה-מורגן: "או" הופך ל"וגם" וכל חלק נשלל, ולכן $\neg p\wedge\neg\neg q\equiv\neg p\wedge q$. בטעות $\neg p\vee q$ ה"או" לא הוחלף. ב-$\neg p\wedge\neg q$ נשכחה השלילה הכפולה. $p\wedge\neg q$ לא שולל דבר.`,
      recap: "דה-מורגן: מחליפים וגם/או ושוללים כל חלק." },
    { id: "C03-Q3",
      question: String.raw`איזה זוג פסוקים אינו שקול לוגית?`,
      options: [
        { id: "a", value: String.raw`$p\to q$ מול $q\to p$` },
        { id: "b", value: String.raw`$p\to q$ מול $\neg q\to\neg p$` },
        { id: "c", value: String.raw`$p\to(q\wedge r)$ מול $(p\to q)\wedge(p\to r)$` },
        { id: "d", value: String.raw`$(p\to r)\wedge(q\to r)$ מול $(p\vee q)\to r$` },
      ],
      correctId: "a",
      explanation: String.raw`ההיפוך $q\to p$ שונה מ-$p\to q$ בשורה $p$ שקר ו-$q$ אמת. הקונטרה-פוזיטיב שקול לגרירה. $p\to(q\wedge r)$ שקול ל-$(p\to q)\wedge(p\to r)$ (שניהם אומרים: אם $p$ אז גם $q$ וגם $r$). $(p\to r)\wedge(q\to r)$ שקול ל-$(p\vee q)\to r$ (בכל מקרה ש-$p$ או $q$ אמת, $r$ אמת).`,
      recap: "גרירה שקולה לקונטרה-פוזיטיב שלה, לא להיפוך שלה." },
    { id: "C03-Q4",
      step: { type: "findbug",
        prompt: String.raw`מפשטים את $\neg\big(p\wedge(q\to r)\big)$. באיזו שורה הטעות?`,
        lines: [
          String.raw`$\neg\big(p\wedge(q\to r)\big)\equiv\neg p\vee\neg(q\to r)$`,
          String.raw`$\equiv\neg p\vee(\neg q\wedge r)$`,
          String.raw`ולכן הפסוק שקר בדיוק כש-$p$ אמת וגם $q\to r$ אמת.`,
        ],
        bugIndex: 1,
        explain: String.raw`$\neg(q\to r)\equiv q\wedge\neg r$, ולא $\neg q\wedge r$. השורה הנכונה: $\neg p\vee(q\wedge\neg r)$. שלילת גרירה משאירה את ההנחה ושוללת את המסקנה.` },
      recap: String.raw`$\neg(q\to r)\equiv q\wedge\neg r$.` },
    { bankId: "22A-B-Q1a", recap: "שקילות בטבלה: עמודה לכל צד, ומשווים שורה-שורה בכל שמונה השורות." },
    { bankId: "23A-B-Q1a", recap: String.raw`$p\to(q\vee r)$ ו-$(p\to q)\vee(p\to r)$: שתי העמודות שקר רק בשורה $p$ אמת, $q$ ו-$r$ שקר.` },
  ],
});
