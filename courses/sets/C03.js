/* sets, level 3 - set identities: De Morgan and element chasing. ai-verified (tools/verify/needhelp/sets/check.py) */
COURSE_LEVEL("sets", {
  id: "C03", order: 3, icon: "🔗", title: "זהויות, דה-מורגן ומרדף איברים",
  goal: "אחרי השלב הזה אפשר להוכיח הכלה או שוויון של קבוצות במרדף איברים, ולהפריך טענה בדוגמה נגדית קטנה.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>כל פעולה על קבוצות היא קשר לוגי על השייכות: $\cup$ הוא "או", $\cap$ הוא "וגם", ומשלים או הפרש הם "לא". לכן חוקי הלוגיקה עוברים לקבוצות.</p>
    <div class="lesson-rule">🔑 <b>דה-מורגן:</b> $(A\cup B)^c=A^c\cap B^c$ וגם $(A\cap B)^c=A^c\cup B^c$.<br>
    <b>עם הפרש:</b> $A-(B\cup C)=(A-B)\cap(A-C)$ וגם $A-(B\cap C)=(A-B)\cup(A-C)$.<br>
    <b>מרדף איברים</b> להוכחת $X\subseteq Y$: לוקחים $x\in X$ כללי, פורקים לפי ההגדרות, ומגיעים ל-$x\in Y$. לשוויון מוכיחים את שתי ההכלות.</div>
    <div class="lesson-ex">נוכיח $(B-A)\cup(C-A)\subseteq(B\cup C)-A$.<br>
    יהי $x\in(B-A)\cup(C-A)$. אז $x\in B-A$ או $x\in C-A$, כלומר ($x\in B$ וגם $x\notin A$) או ($x\in C$ וגם $x\notin A$).<br>
    בשני המקרים $x\notin A$, וגם $x\in B$ או $x\in C$. לכן $x\in B\cup C$ וגם $x\notin A$, כלומר $x\in(B\cup C)-A$.</div>
    <div class="lesson-trap">⚠️ דוגמה אחת לא מוכיחה זהות. אבל כדי <b>להפריך</b> מספיקה דוגמה נגדית: קבוצות קטנות כמו $A=\{1\}$ ו-$B=\{2\}$ מספיקות לרוב.</div>` },
  questions: [
    { id: "C03-Q1",
      question: String.raw`איזה ביטוי שווה ל-$A-(B\cup C)$ לכל שלוש קבוצות?`,
      options: [
        { id: "a", value: String.raw`$(A-B)\cap(A-C)$` },
        { id: "b", value: String.raw`$(A-B)\cup(A-C)$` },
        { id: "c", value: String.raw`$(A-B)\cup C$` },
        { id: "d", value: String.raw`$(A-B)-(A-C)$` },
      ],
      correctId: "a",
      explanation: String.raw`$x\in A-(B\cup C)$ אם $x\in A$ וגם $x\notin B$ וגם $x\notin C$, כלומר $x\in A-B$ וגם $x\in A-C$. $(A-B)\cup(A-C)$ שווה ל-$A-(B\cap C)$ וגדול מדי. $(A-B)\cup C$ כולל איברים של $C$. $(A-B)-(A-C)$ דורש $x\in C$, ההפך ממה שצריך.`,
      recap: "הפרש מאיחוד = חיתוך של ההפרשים (דה-מורגן)." },
    { id: "C03-Q2",
      question: String.raw`איזו טענה נכונה לכל שלוש קבוצות $A,B,C$?`,
      options: [
        { id: "a", value: String.raw`$A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$` },
        { id: "b", value: String.raw`$A-(B-C)=(A-B)-C$` },
        { id: "c", value: String.raw`$(A\cup B)-C=A\cup(B-C)$` },
        { id: "d", value: String.raw`$A\cup(B\cap C)=(A\cup B)\cap C$` },
      ],
      correctId: "a",
      explanation: String.raw`זה חוק הפילוג. האחרות נכשלות בדוגמאות קטנות: עם $A=C=\{1\}$ ו-$B=\varnothing$ אגף שמאל של $A-(B-C)=(A-B)-C$ הוא $\{1\}$ ואגף ימין $\varnothing$. עם $A=C=\{1\}$ ו-$B=\varnothing$ ב-$(A\cup B)-C=A\cup(B-C)$ השמאלי ריק והימני $\{1\}$. עם $A=\{1\}$ ו-$B=C=\varnothing$ ב-$A\cup(B\cap C)=(A\cup B)\cap C$ השמאלי $\{1\}$ והימני ריק.`,
      recap: "פילוג עובד כמו בלוגיקה: וגם על או, או על וגם." },
    { id: "C03-Q3",
      step: { type: "order",
        prompt: String.raw`סדרו את הוכחת ההכלה $(B\cup C)-A\subseteq(B-A)\cup(C-A)$.`,
        lines: [
          String.raw`יהי $x\in(B\cup C)-A$.`,
          String.raw`אז $x\in B\cup C$ וגם $x\notin A$.`,
          String.raw`כלומר ($x\in B$ או $x\in C$) וגם $x\notin A$.`,
          String.raw`לפי הפילוג: ($x\in B$ וגם $x\notin A$) או ($x\in C$ וגם $x\notin A$).`,
          String.raw`כלומר $x\in B-A$ או $x\in C-A$, ולכן $x\in(B-A)\cup(C-A)$.`,
        ],
        explain: "לוקחים איבר כללי באגף שמאל, פורקים לפי הגדרות ההפרש והאיחוד, מפלגים, ומרכיבים בחזרה את אגף ימין." },
      recap: "מרדף איברים: איבר כללי, הגדרות, לוגיקה, הרכבה." },
    { id: "C03-Q4",
      question: String.raw`רוצים להפריך את הטענה "$A-B=B-A$ לכל שתי קבוצות". איזו דוגמה מפריכה אותה?`,
      options: [
        { id: "a", value: String.raw`$A=\{1\}$ וגם $B=\varnothing$` },
        { id: "b", value: String.raw`$A=B=\{1\}$` },
        { id: "c", value: String.raw`$A=B=\varnothing$` },
        { id: "d", value: String.raw`אין דוגמה כזו, הטענה נכונה` },
      ],
      correctId: "a",
      explanation: String.raw`עם $A=\{1\}$ ו-$B=\varnothing$: $A-B=\{1\}$ אבל $B-A=\varnothing$. כש-$A=B$ שני ההפרשים ריקים ושווים, כך שזו לא דוגמה נגדית. הטענה שקרית, כפי שהדוגמה מראה.`,
      recap: "דוגמה נגדית: קבוצות קטנות שבהן שני האגפים שונים." },
    { bankId: "24A-A-Q3a", recap: String.raw`$A\setminus X=A\cap X^c$, ואז דה-מורגן על $(B\cap C)^c$.` },
    { bankId: "25A-A-Q3c", recap: "מרדף איברים: מפרקים את ההפרש והאיחוד ומפלגים את ה\"וגם\" על ה\"או\"." },
  ],
});
