/* cardinality, level 6 - boss: real exam questions. ai-verified (tools/verify/needhelp/cardinality/check.py) */
COURSE_LEVEL("cardinality", {
  id: "C06", order: 6, icon: "🏆", title: "בוס: שאלות מבחן אמיתיות", boss: true,
  goal: "אחרי השלב הזה אפשר לפתור את שאלות העוצמות מהמבחנים: סנדוויץ' לבנות מנייה, סנדוויץ' לרצף והפרכה בין שתי העוצמות.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>שש שאלות אמיתיות. מזכירים את הדרך:</p>
    <div class="lesson-rule">🔑 <b>בת מנייה:</b> תת-קבוצה אינסופית מפורשת בפנים (כמו $\{a+\frac1n\}$), והכלה ב-$\mathbb{Q}$ בחוץ.<br>
    <b>רצף:</b> קטע פתוח בפנים, $\mathbb{R}$ בחוץ, ואז קנטור-שרדר-ברנשטיין.<br>
    <b>הפרכה:</b> $\aleph_0<\mathfrak{c}$, ולכן קבוצה בת מנייה וקבוצה בעוצמת הרצף אינן שוות עוצמה.</div>` },
  questions: [
    { bankId: "18A-A-Q1b", recap: String.raw`$\{-1,-2,\dots\}\subseteq\mathbb{Q}-\mathbb{N}\subseteq\mathbb{Q}$, ולכן $\aleph_0$. ובסעיף השני הדוגמה הנגדית $A=\{1\}$ ו-$B=\{2\}$.` },
    { bankId: "18A-B-Q1b", recap: String.raw`$\{\frac1{2^n}\}\subseteq\mathbb{Q}\cap(0,1)\subseteq\mathbb{Q}$. בסעיף השני $(\{1\},\{2\})$ אינו תת-קבוצה של $A\times B$.` },
    { bankId: "19A-B-Q5c", recap: String.raw`$|\mathbb{N}\times\mathbb{N}|=\aleph_0$, ו-$\mathbb{Q}\cap(1,5]$ בסנדוויץ' בין $\{1+\frac1n\}$ ל-$\mathbb{Q}$.` },
    { bankId: "19S-A-Q5b", recap: String.raw`האיחוד מוכל ב-$\mathbb{Q}$ ומכיל את $\{1+\frac1n\}$, ולכן $\aleph_0=|\mathbb{Z}|$.` },
    { bankId: "22A-A-Q8a", recap: String.raw`$(0,1)\subseteq A\subseteq\mathbb{R}$, ולכן $|A|=\mathfrak{c}$.` },
    { bankId: "25A-A-Q4c", recap: String.raw`שתי הקבוצות בסנדוויץ' בין $(0,1)$ ל-$\mathbb{R}$. בסעיף השני: יחידות הפירוק נותנת חח"ע, ול-$2$ אין מקור.` },
  ],
});
