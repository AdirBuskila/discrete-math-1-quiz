/* sets, level 2 - operations on sets and Venn diagrams. ai-verified (tools/verify/needhelp/sets/check.py) */
COURSE_LEVEL("sets", {
  id: "C02", order: 2, icon: "⭕", title: "פעולות על קבוצות ודיאגרמת ון",
  goal: "אחרי השלב הזה אפשר לחשב איחוד, חיתוך, הפרש, משלים והפרש סימטרי, ולזהות כל אחד מהם כאזור בדיאגרמת ון.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <table>
      <tr><th>פעולה</th><th>סימן</th><th>$x$ שייך כאשר</th></tr>
      <tr><td>איחוד</td><td>$A\cup B$</td><td>$x\in A$ או $x\in B$</td></tr>
      <tr><td>חיתוך</td><td>$A\cap B$</td><td>$x\in A$ וגם $x\in B$</td></tr>
      <tr><td>הפרש</td><td>$A-B$</td><td>$x\in A$ וגם $x\notin B$</td></tr>
      <tr><td>משלים</td><td>$A^c$</td><td>$x\in U$ וגם $x\notin A$</td></tr>
      <tr><td>הפרש סימטרי</td><td>$A\Delta B$</td><td>$x$ בדיוק באחת מהשתיים</td></tr>
    </table>
    <p>$U$ היא קבוצת האם (העולם). $A\Delta B=(A-B)\cup(B-A)=(A\cup B)-(A\cap B)$.</p>
    <div class="lesson-rule">🔑 בדיאגרמת ון של שתי קבוצות יש ארבעה אזורים: רק $A$, רק $B$, שתיהן, ואף אחת. כל ביטוי הוא איחוד של חלק מהאזורים. כדי לבדוק אם שני ביטויים שווים, בודקים אם הם מכסים את אותם אזורים.</div>
    <div class="lesson-ex">$U=\{1,\dots,8\}$ ו-$A=\{1,2,3,4\}$ ו-$B=\{3,4,5,6\}$.<br>
    $A\cup B=\{1,\dots,6\}$ וגם $A\cap B=\{3,4\}$ וגם $A-B=\{1,2\}$.<br>
    $A\Delta B=\{1,2,5,6\}$ ואילו $(A\cup B)^c=\{7,8\}$.</div>
    <div class="lesson-trap">⚠️ $A-B\ne B-A$ בדרך כלל. ו-$A\Delta A=\varnothing$ בעוד $A\Delta\varnothing=A$.</div>` },
  questions: [
    { id: "C02-Q1",
      step: { type: "numeric",
        prompt: String.raw`$A=\{1,2,\dots,10\}$ ו-$B=\{2,4,6,\dots,20\}$. כמה איברים יש ב-$A\Delta B$?`,
        answer: 10, tol: 0,
        explain: String.raw`$A\cap B=\{2,4,6,8,10\}$ עם $5$ איברים. $|A-B|=10-5=5$ וגם $|B-A|=10-5=5$, ולכן $|A\Delta B|=5+5=10$.` },
      recap: String.raw`$|A\Delta B|=|A|+|B|-2|A\cap B|$.` },
    { id: "C02-Q2",
      step: { type: "numeric",
        prompt: String.raw`$U=\{1,\dots,20\}$, $A$ קבוצת הזוגיים ב-$U$ ו-$B$ קבוצת המתחלקים ב-$3$ ב-$U$. כמה איברים יש ב-$(A\cup B)^c$?`,
        answer: 7, tol: 0,
        explain: String.raw`$|A|=10$ וגם $|B|=6$ וגם $|A\cap B|=3$ (המתחלקים ב-$6$: $6,12,18$). $|A\cup B|=10+6-3=13$, ולכן $|(A\cup B)^c|=20-13=7$.` },
      recap: "משלים: כל העולם פחות הקבוצה." },
    { id: "C02-Q3",
      question: String.raw`איזה ביטוי מתאר את האזור "ב-$A$ או ב-$B$ אבל לא בשתיהן"?`,
      options: [
        { id: "a", value: String.raw`$(A\cup B)-(A\cap B)$` },
        { id: "b", value: String.raw`$(A\cup B)-B$` },
        { id: "c", value: String.raw`$(A\cap B)^c$` },
        { id: "d", value: String.raw`$A^c\cup B^c$` },
      ],
      correctId: "a",
      explanation: String.raw`$(A\cup B)-(A\cap B)$ הוא בדיוק $A\Delta B$. $(A\cup B)-B=A-B$ ומשמיט את "רק $B$". $(A\cap B)^c$ ו-$A^c\cup B^c$ שוות זו לזו (דה-מורגן), ושתיהן כוללות גם את האזור שמחוץ לשתי הקבוצות.`,
      recap: String.raw`$A\Delta B$ = האיחוד פחות החיתוך.` },
    { id: "C02-Q4",
      question: String.raw`תהי $A\ne\varnothing$. מהו $A\Delta A$, ומהו $A\Delta\varnothing$?`,
      options: [
        { id: "a", value: String.raw`$A\Delta A=\varnothing$ וגם $A\Delta\varnothing=A$` },
        { id: "b", value: String.raw`$A\Delta A=A$ וגם $A\Delta\varnothing=\varnothing$` },
        { id: "c", value: String.raw`שתיהן שוות ל-$A$` },
        { id: "d", value: String.raw`שתיהן שוות ל-$\varnothing$` },
      ],
      correctId: "a",
      explanation: String.raw`$A\Delta A=(A-A)\cup(A-A)=\varnothing$: כל איבר נמצא בשתיהן. $A\Delta\varnothing=(A-\varnothing)\cup(\varnothing-A)=A$: כל איבר של $A$ נמצא בדיוק באחת מהשתיים.`,
      recap: String.raw`$A\Delta A=\varnothing$ וגם $A\Delta\varnothing=A$.` },
    { bankId: "19S-A-Q1b", recap: String.raw`$B_1=A$ נותן $A\Delta A=\varnothing$, ו-$B_2=\varnothing$ נותן $A\Delta\varnothing=A$.` },
  ],
});
