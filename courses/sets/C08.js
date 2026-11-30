/* sets, level 8 - boss: real exam questions. ai-verified (tools/verify/needhelp/sets/check.py) */
COURSE_LEVEL("sets", {
  id: "C08", order: 8, icon: "🏆", title: "בוס: שאלות מבחן אמיתיות", boss: true,
  goal: "אחרי השלב הזה אפשר לפתור את שאלות הקבוצות מהמבחנים: חישובי גודל, ספירת תתי-קבוצות, זהויות וקונטרה-פוזיטיב.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>שש שאלות אמיתיות. מזכירים את הדרך:</p>
    <div class="lesson-rule">🔑 <b>גדלים:</b> $|A\times B|=|A||B|$ וגם $|P(A)|=2^{|A|}$ וגם $|A\cup B|=|A|+|B|-|A\cap B|$. בקבוצות של חזקות ראשוניים מוצאים קודם את החיתוך.<br>
    <b>תתי-קבוצות עם תנאי:</b> חובה, אסור, חופשי, והתשובה $2^k$ כש-$k$ מספר האיברים החופשיים.<br>
    <b>זהויות:</b> מרדף איברים, ושתי הכלות לשוויון.<br>
    <b>קונטרה-פוזיטיב:</b> אי-הכלה נותנת איבר מפורש.</div>` },
  questions: [
    { bankId: "22A-A-Q2b", recap: String.raw`$|A\cap B|=20$ וגם $|A-B|=380$ וגם $|A\times B|=400^2$.` },
    { bankId: "22A-A-Q4b", recap: String.raw`אי-זוגי אחד מתוך $n+1$, וכל אחד מ-$n$ הזוגיים חופשי: $(n+1)2^n$. ולגודל: $2^{2n+1}-2-(2n+1)$.` },
    { bankId: "22A-B-Q4b", recap: String.raw`הזוגיים חובה והאי-זוגיים חופשיים: $2^{n+1}$.` },
    { bankId: "22A-B-Q2c", recap: String.raw`אם $A-B\not\subseteq C$ יש $x\in A$ שאינו ב-$B$ ואינו ב-$C$, ולכן $A\not\subseteq B\cup C$.` },
    { bankId: "25A-B-Q4c", recap: String.raw`$x\in C-A$ נמצא באגף שמאל (דרך $C$) ולא באגף ימין (כי $x\notin A$).` },
    { bankId: "19A-B-Q2d", recap: "שתי הכלות במרדף איברים: זוג $(x,y)$ עם $x\\in A$ ו-$y$ גם ב-$B$ וגם ב-$C$." },
  ],
});
