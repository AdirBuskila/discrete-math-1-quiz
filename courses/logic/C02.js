/* logic, level 2 - truth tables, tautology, contradiction. ai-verified (tools/verify/needhelp/logic/check.py) */
COURSE_LEVEL("logic", {
  id: "C02", order: 2, icon: "📋", title: "טבלאות אמת, טאוטולוגיה וסתירה",
  goal: "אחרי השלב הזה אפשר לבנות טבלת אמת לפסוק עם שלושה משתנים ולהכריע אם הוא טאוטולוגיה, סתירה או אף אחד מהם.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>טבלת אמת עוברת על <b>כל</b> ההשמות של ערכי אמת למשתנים. עם $n$ משתנים יש $2^n$ שורות: עם שלושה משתנים יש $8$ שורות.</p>
    <div class="lesson-rule">🔑 בונים עמודה לכל תת-פסוק, מהפנימי לחיצוני, ורק בסוף את הפסוק כולו.<br>
    <b>טאוטולוגיה:</b> פסוק שערכו אמת בכל השורות.<br>
    <b>סתירה:</b> פסוק שערכו שקר בכל השורות.</div>
    <div class="lesson-ex">$S=(p\to q)\wedge p$. עמודה ל-$p\to q$ ואז החיבור עם $p$:
    <table>
      <tr><th>$p$</th><th>$q$</th><th>$p\to q$</th><th>$S$</th></tr>
      <tr><td>$T$</td><td>$T$</td><td>$T$</td><td>$T$</td></tr>
      <tr><td>$T$</td><td>$F$</td><td>$F$</td><td>$F$</td></tr>
      <tr><td>$F$</td><td>$T$</td><td>$T$</td><td>$F$</td></tr>
      <tr><td>$F$</td><td>$F$</td><td>$T$</td><td>$F$</td></tr>
    </table>
    $S$ אמת רק בשורה הראשונה, ולכן $S\to q$ הוא טאוטולוגיה: בשורה היחידה שבה ההנחה $S$ אמת, גם $q$ אמת.</div>
    <p>הדוגמה הקלאסית לסתירה: $p\wedge\neg p$ ("יורד גשם וגם לא יורד גשם"). הדוגמה הקלאסית לטאוטולוגיה: $p\vee\neg p$.</p>
    <div class="lesson-trap">⚠️ כדי להראות שפסוק <b>אינו</b> טאוטולוגיה מספיקה שורה אחת שבה הוא שקר. כדי להראות שהוא כן טאוטולוגיה צריך את כל השורות (או טיעון שאין שורה כזו).</div>` },
  questions: [
    { id: "C02-Q1",
      step: { type: "numeric",
        prompt: String.raw`כמה שורות יש בטבלת האמת של פסוק עם ארבעה משתנים $p,q,r,s$?`,
        answer: 16, tol: 0,
        explain: String.raw`לכל משתנה שני ערכים, ולכן $2^4=16$ שורות.` },
      recap: String.raw`$n$ משתנים: $2^n$ שורות.` },
    { id: "C02-Q2",
      step: { type: "numeric",
        prompt: String.raw`בכמה מתוך שמונה השורות של טבלת האמת הפסוק $(p\vee q)\to r$ אמת?`,
        answer: 5, tol: 0,
        explain: String.raw`הגרירה שקר רק כש-$p\vee q$ אמת ו-$r$ שקר. כש-$r$ שקר יש 3 השמות שבהן $p\vee q$ אמת, ולכן הפסוק שקר ב-3 שורות ואמת ב-$8-3=5$.` },
      recap: "סופרים את השורות שבהן הגרירה נכשלת ומחסירים מהסך." },
    { id: "C02-Q3",
      question: "איזה מהפסוקים הבאים הוא טאוטולוגיה?",
      options: [
        { id: "a", value: String.raw`$(p\wedge q)\to p$` },
        { id: "b", value: String.raw`$p\to(p\wedge q)$` },
        { id: "c", value: String.raw`$(p\vee q)\to p$` },
        { id: "d", value: String.raw`$p\wedge\neg p$` },
      ],
      correctId: "a",
      explanation: String.raw`$(p\wedge q)\to p$: אם $p\wedge q$ אמת אז בפרט $p$ אמת, ולכן אין שורה שבה הגרירה נכשלת. $p\to(p\wedge q)$ נכשל כש-$p$ אמת ו-$q$ שקר. $(p\vee q)\to p$ נכשל כש-$p$ שקר ו-$q$ אמת. $p\wedge\neg p$ הוא סתירה.`,
      recap: "טאוטולוגיה = אין אף שורה שבה הפסוק שקר." },
    { id: "C02-Q4",
      question: String.raw`מה אפשר לומר על הפסוק $(p\to q)\wedge(p\wedge\neg q)$?`,
      options: [
        { id: "a", value: "הוא סתירה" },
        { id: "b", value: "הוא טאוטולוגיה" },
        { id: "c", value: "הוא אמת בשורה אחת בדיוק" },
        { id: "d", value: "הוא אמת בשתי שורות בדיוק" },
      ],
      correctId: "a",
      explanation: String.raw`$p\wedge\neg q$ אמת רק כש-$p$ אמת ו-$q$ שקר, ובדיוק בשורה הזו $p\to q$ שקר. לכן החיבור "וגם" שקר בכל ארבע השורות, והפסוק הוא סתירה.`,
      recap: "סתירה = הפסוק שקר בכל שורה." },
    { bankId: "19A-A-Q1a", recap: "סתירה: שקר בכל השמה, למשל \"חוה אוכלת תפוח וגם לא אוכלת תפוח\"." },
    { bankId: "26A-A-Q1a", recap: "טאוטולוגיה נבדקת על כל שמונה השורות. מספיק לחפש שורה שבה הגרירה נכשלת ולהראות שאין כזו." },
  ],
});
