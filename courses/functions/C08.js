/* functions, level 8 - boss: real exam questions. ai-verified (tools/verify/needhelp/functions/check.py) */
COURSE_LEVEL("functions", {
  id: "C08", order: 8, icon: "🏆", title: "בוס: שאלות מבחן אמיתיות", boss: true,
  goal: "אחרי השלב הזה אפשר לפתור את שאלות הפונקציות מהמבחנים: הגדרות, הוכחת חח\"ע ועל, הפיכות וספירת פונקציות.",
  source: "ai-verified",
  lesson: { html: String.raw`
    <p>שש שאלות אמיתיות. מזכירים את הדרך:</p>
    <div class="lesson-rule">🔑 <b>חח"ע:</b> מ-$f(x_1)=f(x_2)$ מגיעים ל-$x_1=x_2$. בפונקציות על זוגות עם חזקות של ראשוניים, לפי יחידות הפירוק.<br>
    <b>על:</b> לכל $b$ כללי מציגים מקור, או מראים ערך אחד בלי מקור.<br>
    <b>הפיכה:</b> חח"ע וגם על. בטווח סופי: הטווח הוא התמונה.<br>
    <b>ספירה:</b> הפיכה עם $f(X)=X$ נותנת מכפלה של עצרות.</div>` },
  questions: [
    { bankId: "18A-A-Q1a", recap: "חח\"ע שאינה על: טווח גדול מהתחום. על שאינה חח\"ע: טווח קטן מהתחום." },
    { bankId: "23A-A-Q1c", recap: String.raw`ל-$3$ אין מקור, ולכן לא על. חח"ע לפי יחידות הפירוק של $2^m5^n$.` },
    { bankId: "23A-B-Q1c", recap: String.raw`כל $q\ge1$ הוא $2^n$ כפול מספר אי-זוגי $2m+1$, ולכן יש מקור.` },
    { bankId: "26A-A-Q5b", recap: String.raw`הרכיב הראשון נותן $x_1=x_2$. ל-$(1,1)$ אין מקור, ולכן לא הפיכה.` },
    { bankId: "26A-A-Q4b", recap: String.raw`$\gcd(12,x)$ הוא תמיד מחלק של $12$, וכל מחלק מתקבל: $A=\{1,2,3,4,6,12\}$.` },
    { bankId: "19A-A-Q4c", recap: String.raw`שלוש קבוצות שכל אחת עוברת לעצמה: $3!\cdot4!\cdot3!$.` },
  ],
});
