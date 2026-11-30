/* functions, level 7 - growth rates of functions. ai-verified (tools/verify/needhelp/functions/check.py) */
COURSE_LEVEL("functions", {
  id: "C07", order: 7, icon: "📈", title: "קצב גדילה של פונקציות",
  goal: "אחרי השלב הזה אפשר לסדר פונקציות לפי קצב הגדילה שלהן ולהכריע אם $f(n)=O(g(n))$ בעזרת מנה או חסם.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>כשמשווים פונקציות על הטבעיים מתעניינים במה שקורה עבור $n$ גדול. $f(n)=O(g(n))$ אם קיימים $c>0$ ו-$n_0$ כך ש-$f(n)\le c\cdot g(n)$ לכל $n\ge n_0$: מכפלה בקבוע לא משנה את קצב הגדילה.</p>
    <div class="lesson-rule">🔑 סולם הגדילה (כל אחת גדלה לאט יותר מהבאה):<br>
    $\log n\ \ll\ \sqrt n\ \ll\ n\ \ll\ n\log n\ \ll\ n^2\ \ll\ n^3\ \ll\ 2^n\ \ll\ 3^n\ \ll\ n!\ \ll\ n^n$<br>
    <b>מבחן המנה:</b> אם $\frac{f(n)}{g(n)}\to0$ אז $f=O(g)$ ו-$g\ne O(f)$. אם המנה שואפת לקבוע חיובי, כל אחת $O$ של השנייה.</div>
    <div class="lesson-ex">$f(n)=3n^2+100n$. לכל $n\ge1$: $100n\le100n^2$, ולכן $f(n)\le103n^2$, ו-$f=O(n^2)$ עם $c=103$ ו-$n_0=1$.<br>
    $\frac{n^3}{2^n}\to0$, ולכן $n^3=O(2^n)$. אבל בהתחלה $n^3$ גדול יותר: $2^9=512<729=9^3$, ורק מ-$n=10$ והלאה $2^n>n^3$.</div>
    <div class="lesson-trap">⚠️ קבוע במעריך משנה את קצב הגדילה, קבוע מחוץ לו לא: $2^{n+1}=2\cdot2^n=O(2^n)$, אבל $4^n=2^{2n}$ אינו $O(2^n)$, כי $\frac{4^n}{2^n}=2^n$ לא חסום.</div>` },
  questions: [
    { id: "C07-Q1",
      question: "איזו פונקציה גדלה הכי מהר?",
      options: [
        { id: "a", value: String.raw`$n!$` },
        { id: "b", value: String.raw`$100^n$` },
        { id: "c", value: String.raw`$n^{100}$` },
        { id: "d", value: String.raw`$2^{n}\cdot n^{2}$` },
      ],
      correctId: "a",
      explanation: String.raw`$\frac{100^n}{n!}\to0$: מ-$n=200$ והלאה כל צעד מכפיל את $n!$ ביותר מ-$200$ ואת $100^n$ רק ב-$100$, ולכן המנה $\frac{100^n}{n!}$ קטנה לפחות פי $2$ בכל צעד. פולינום כמו $n^{100}$ קטן מכל מעריכית. $2^n n^2$ קטן מ-$3^n$ עבור $n$ גדול, ולכן גם מ-$n!$.`,
      recap: String.raw`פולינום $\ll$ מעריכית $\ll$ עצרת.` },
    { id: "C07-Q2",
      step: { type: "numeric",
        prompt: String.raw`מהו ה-$n_0$ הקטן ביותר כך ש-$2^n>n^3$ לכל $n\ge n_0$?`,
        answer: 10, tol: 0,
        explain: String.raw`$2^9=512<729=9^3$, ואילו $2^{10}=1024>1000=10^3$. מ-$10$ והלאה המנה $\frac{2^n}{n^3}$ רק גדלה (המעבר מ-$n$ ל-$n+1$ מכפיל את $2^n$ ב-$2$ ואת $n^3$ בפחות מ-$1.34$).` },
      recap: String.raw`המעריכית עוקפת את הפולינום, אבל רק מ-$n$ מסוים.` },
    { id: "C07-Q3",
      question: String.raw`איזו טענה שקרית?`,
      options: [
        { id: "a", value: String.raw`$4^n=O(2^n)$` },
        { id: "b", value: String.raw`$2^{n+3}=O(2^n)$` },
        { id: "c", value: String.raw`$5n^2+7=O(n^2)$` },
        { id: "d", value: String.raw`$n\log n=O(n^2)$` },
      ],
      correctId: "a",
      explanation: String.raw`$\frac{4^n}{2^n}=2^n$ לא חסום, ולכן $4^n\ne O(2^n)$. $2^{n+3}=8\cdot2^n$. $5n^2+7\le12n^2$ לכל $n\ge1$. $\log n\le n$, ולכן $n\log n\le n^2$.`,
      recap: "קבוע מחוץ למעריך לא משנה; שינוי בסיס כן." },
    { id: "C07-Q4",
      question: String.raw`מה נכון לגבי $f(n)=n^2$ ו-$g(n)=\frac{n^2}{10}+n$?`,
      options: [
        { id: "a", value: String.raw`$f=O(g)$ וגם $g=O(f)$` },
        { id: "b", value: String.raw`רק $f=O(g)$` },
        { id: "c", value: String.raw`רק $g=O(f)$` },
        { id: "d", value: String.raw`אף אחת אינה $O$ של השנייה` },
      ],
      correctId: "a",
      explanation: String.raw`$\frac{f(n)}{g(n)}=\frac{n^2}{n^2/10+n}\to10$, קבוע חיובי, ולכן כל אחת $O$ של השנייה. במפורש: $f\le10g$ וגם $g\le2f$ לכל $n\ge1$.`,
      recap: "מנה ששואפת לקבוע חיובי: אותו קצב גדילה." },
    { id: "C07-Q5",
      step: { type: "numeric",
        prompt: String.raw`$f(n)=3n^2+100n$. מהו הקבוע $c$ הקטן ביותר כך ש-$f(n)\le c\,n^2$ לכל $n\ge1$?`,
        answer: 103, tol: 0,
        explain: String.raw`$\frac{f(n)}{n^2}=3+\frac{100}{n}$, והוא הכי גדול ב-$n=1$: $103$. לכן $c=103$ הוא הקטן ביותר שמתאים לכל $n\ge1$.` },
      recap: String.raw`הקבוע צריך להתאים גם ל-$n$ הקטן ביותר בטווח.` },
  ],
});
