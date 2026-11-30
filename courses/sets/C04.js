/* sets, level 4 - the power set. ai-verified (tools/verify/needhelp/sets/check.py) */
COURSE_LEVEL("sets", {
  id: "C04", order: 4, icon: "💡", title: "קבוצת החזקה",
  goal: "אחרי השלב הזה אפשר לרשום את קבוצת החזקה של קבוצה קטנה ולחשב את גודלה, גם כשהאיברים הם קבוצות.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p><b>קבוצת החזקה</b> של $A$ היא קבוצת כל תתי-הקבוצות של $A$: $P(A)=\{X\mid X\subseteq A\}$. לכן $X\in P(A)$ אם ורק אם $X\subseteq A$.</p>
    <div class="lesson-rule">🔑 אם $|A|=n$ אז $|P(A)|=2^n$: לכל איבר בוחרים אם הוא בתת-הקבוצה או לא. תמיד $\varnothing\in P(A)$ וגם $A\in P(A)$.</div>
    <div class="lesson-ex">$P(\varnothing)=\{\varnothing\}$ (איבר אחד, $2^0=1$).<br>
    $P(\{\varnothing\})=\{\varnothing,\{\varnothing\}\}$ (שני איברים).<br>
    $P(\{a,b\})=\{\varnothing,\{a\},\{b\},\{a,b\}\}$.</div>
    <p>כשאיברי $A$ הם קבוצות, קודם סופרים כמה איברים שונים יש ב-$A$ (כל איבר נספר פעם אחת, כמה שלא יהיה מורכב), ורק אז מחשבים $2^n$.</p>
    <div class="lesson-trap">⚠️ $P(\varnothing)$ אינה ריקה: יש בה איבר אחד, $\varnothing$. ו-$a\in A$ לא אומר $a\in P(A)$; מה שנכון הוא $\{a\}\in P(A)$.</div>` },
  questions: [
    { id: "C04-Q1",
      step: { type: "numeric",
        prompt: String.raw`כמה איברים יש ב-$P\big(P(\{1,2\})\big)$?`,
        answer: 16, tol: 0,
        explain: String.raw`$|P(\{1,2\})|=2^2=4$, ולכן $|P(P(\{1,2\}))|=2^4=16$.` },
      recap: String.raw`$|P(A)|=2^{|A|}$, ומפעילים פעמיים.` },
    { id: "C04-Q2",
      question: String.raw`$A=\{1,\{2\}\}$. איזו טענה נכונה?`,
      options: [
        { id: "a", value: String.raw`$\{\{2\}\}\in P(A)$` },
        { id: "b", value: String.raw`$\{2\}\in P(A)$` },
        { id: "c", value: String.raw`$1\in P(A)$` },
        { id: "d", value: String.raw`$|P(A)|=8$` },
      ],
      correctId: "a",
      explanation: String.raw`$\{\{2\}\}\subseteq A$ כי $\{2\}\in A$, ולכן $\{\{2\}\}\in P(A)$. $\{2\}\not\subseteq A$ כי $2\notin A$. איברי $P(A)$ הם תתי-קבוצות של $A$, ו-$1$ אינו תת-קבוצה של $A$. ל-$A$ יש שני איברים, ולכן $|P(A)|=4$.`,
      recap: String.raw`$X\in P(A)$ אם ורק אם $X\subseteq A$.` },
    { id: "C04-Q3",
      step: { type: "numeric",
        prompt: String.raw`כמה איברים יש ב-$P\big(\{\varnothing,\{\varnothing\},\{\{\varnothing\}\},\{\varnothing,\{\varnothing\}\}\}\big)$?`,
        answer: 16, tol: 0,
        explain: String.raw`בקבוצה הפנימית $4$ איברים שונים זה מזה (כל אחד קבוצה אחרת), ולכן $2^4=16$.` },
      recap: "סופרים את האיברים החיצוניים בלבד, ואז מעלים את 2 בחזקתם." },
    { id: "C04-Q4",
      question: String.raw`מהי $P(\{\varnothing\})$?`,
      options: [
        { id: "a", value: String.raw`$\{\varnothing,\{\varnothing\}\}$` },
        { id: "b", value: String.raw`$\{\varnothing\}$` },
        { id: "c", value: String.raw`$\varnothing$` },
        { id: "d", value: String.raw`$\{\{\varnothing\}\}$` },
      ],
      correctId: "a",
      explanation: String.raw`ל-$\{\varnothing\}$ איבר אחד, ולכן שתי תתי-קבוצות: הריקה $\varnothing$ והקבוצה כולה $\{\varnothing\}$. $\{\varnothing\}$ היא $P(\varnothing)$. $\varnothing$ אינה קבוצת חזקה של שום קבוצה. ב-$\{\{\varnothing\}\}$ חסרה תת-הקבוצה הריקה.`,
      recap: "קבוצת חזקה תמיד מכילה את הריקה ואת הקבוצה עצמה." },
    { bankId: "24A-A-Q1b", recap: String.raw`$P(\emptyset)=\{\emptyset\}$, אחריו $\{\emptyset,\{\emptyset\}\}$, ובשלב השלישי ארבעה איברים.` },
    { bankId: "19A-A-Q1b", recap: "בקבוצה החיצונית שלושה איברים שונים, ולכן $2^3=8$." },
  ],
});
