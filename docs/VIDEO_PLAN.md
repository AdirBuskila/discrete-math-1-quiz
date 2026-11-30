# Video plan: בדידה 1 (discrete-math-1-quiz)

One narrated video per guided level (presenter Shosh, 4–6 min): title → idea → 1–2 worked examples → one exam
question (or part) with its trap → ~20 s recap. Boss levels become walkthroughs of 2–3 exam questions/parts.
Config: `videos/app_config.py` (LETTER map: I = induction, R = relations, N = number_theory, K = counting; video id =
letter + level number, e.g. R03 = relations/C03). Scripts: `videos/<course>/<ID>/<ID>.py`. Rules:
`course-factory/docs/video-agent-brief.md`. Reference script: `videos/induction/I01/I01.py`.

Exam anchors below are candidates. Each must be checked by the course agent against every quiz item of its course
(read all `courses/<course>/C0N.js` questions) before use. Bank ids in `quiz_ids()` (all 20 come from the four boss
levels) are refused by the gate. "original בסגנון מבחן" = bank={} with an exam-style question written for the video.
Many bank items are `official: false, confidence: med`: verify the bank's solution by assert, do not trust it.

Content twins to avoid (not in quiz_ids, but the same item as a quiz/boss question or a quiz fragment):
- induction: 18A-A-Q2a (= boss 24A-A-Q2a), 19S-A-Q2a (= boss 25A-A-Q2a), 23A-B-Q2a (= boss 26A-A-Q2a),
  19A-A-Q2a (n²<2ⁿ, n≥5 = C06 quiz), 22A-B-Q6a (version twin of 22A-B-Q2a, used by I01).
- relations: 24A-A-Q4a (4|(x+3y) = C04/C05/C06 quizzes), 22A-A-Q3a (3x+5y even = C04 quiz), 19A-A-Q1c (# eq. relations
  on {1,2,3}: answers the C03 quiz "exactly two classes").
- number_theory: 22A-A-Q1c (= C03 quiz), 25A-B-Q4b(1) (= C07 quiz), 23A-B-Q3c (46|gcd = C07 quiz), 22A-B-Q1c/Q5c
  (40! → p=41 = C07 quiz).
- counting: 18A-B-Q4a (same sum as boss 19A-B-Q3c), 20A-A-Q4c (Σ|B|, part of boss 18B-A-Q4a).

## induction (I)

| Video | Level | Title | Goal | Boss | Worked examples (new, not quiz items) | Exam anchor |
|---|---|---|---|---|---|---|
| I01 | C01 | הרעיון: דומינו | שני החלקים של הוכחה באינדוקציה ומה מניחים בכל אחד | – | 1+4+7+…+(3n−2)=n(3n−1)/2 (base, step, conclusion); "n²+n odd": the step holds, the base fails | 22A-B-Q2a (n²≤5ⁿ) — **done** |
| I02 | C02 | כותבים P(k+1) ובודקים בסיס | לכתוב P(k+1) במדויק ולבדוק בסיס על שני האגפים | – | 2+6+10+…+(4n−2)=2n² → P(k+1) and its last term; 9∣(10ⁿ−1) → P(k+1); base with both sides | 18B-A-Q2a(1) (1+5+…+(4n−3)): only write P(k+1) and the base (leave the step to I03) |
| I03 | C03 | זהויות סכום: מפרקים איבר אחרון | זהות סכום עם גבול תחתון קבוע | – | 1+4+…+(3n−2) full step (or 2+6+…+(4n−2)); 1·3+2·4+…+n(n+2) | 18B-A-Q2a(1) full proof (if I02 does not use it; else original) |
| I04 | C04 | סכומים שהגבולות שלהם תלויים ב-n | P(k)→P(k+1) כששני הגבולות זזים | – | (n+3)+(n+4)+…+(2n+3), term count and what leaves/enters; n+…+3n | 22A-A-Q2a ((n+1)+…+2n) is the C04 quiz claim → use 22A-A-Q6a ((n+2)+…+(2n+2)) or 18A-B-Q2a ((2n+1)+…+(4n+1)) |
| I05 | C05 | סכומי שברים | זהות של סכום שברים עם מכנה מכפלה | – | Σ1/((3i−2)(3i+1)) = n/(3n+1); Σ1/(i(i+2)) partial | original בסגנון מבחן (all exam fraction sums are boss twins) |
| I06 | C06 | אי-שוויונות | בסיס, שרשרת, שימוש בהנחה | – | 3ⁿ>n² (n≥1); 2ⁿ≥n+5 base search | 18B-A-Q2a(2) (n³<10ⁿ) |
| I07 | C07 | התחלקות | ביטוי מתחלק במספר קבוע | – | 3∣(4ⁿ−1); 6∣(n³−n) (5∣(6ⁿ−1) is a C02 quiz claim: avoid) | original בסגנון מבחן (the only exam one, 25A-B-Q2a, is boss) |
| I08 | C08 | הוכחה שלמה וטעויות נפוצות | הוכחה בארבעה חלקים, טעויות מבנה, כמה בסיסים | – | a "proof" that assumes P(k+1); a two-base recurrence (aₙ=aₙ₋₁+2aₙ₋₂ < 3ⁿ) | original בסגנון מבחן |
| I09 | C09 | בוס: שאלות מבחן אמיתיות | שאלת האינדוקציה כפי שהיא במבחן | boss | walkthrough of 2–3 exam questions | 22A-A-Q6a or 18A-B-Q2a (moving bounds), 18B-A-Q2a(2) if I06 doesn't use it (22A-B-Q6a is out: twin of I01's anchor) |

## relations (R)

| Video | Level | Title | Goal | Boss | Worked examples | Exam anchor |
|---|---|---|---|---|---|---|
| R01 | C01 | שלוש התכונות | רפלקסיבי, סימטרי, טרנזיטיבי על יחס קטן | – | relations on {1,2,3,4} (not the C01 quiz ones); missing pairs to close | 22A-B-Q3c (refl+sym+antisym ⇒ equivalence) |
| R02 | C02 | מחלקות שקילות וקבוצת מנה | מחלקת שקילות, מספר מחלקות, A/R | – | x≡y (mod 4) on {1..12}; a listed relation on {1..5} | 19A-B-Q4d (R from Ω, is it a partial order? — only the R part) |
| R03 | C03 | חלוקות וגודל היחס | חלוקה → יחס, \|R\| | – | blocks 4,2,1 on 7 elements; is a family a partition | 19A-A-Q3b (\|R\| with \|B\|=2, \|C\|=3) or 19A-B-Q4c |
| R04 | C04 | יחסים חשבוניים ומחלקות | תנאי התחלקות → קונגרואנציה, מחלקות | – | 3∣(x+2y) ⇒ x≡y (mod 3); 5x+y even | 19A-A-Q3a (2∣(7x+y)) or 23A-B-Q4a (3∣(x+5y)) |
| R05 | C05 | הוכחת יחס שקילות | הוכחה מסודרת של שלוש התכונות, והפרכה | – | 3∣(x+2y) full proof; \|x−y\|≤2 fails transitivity | 22A-B-Q7a / 25A-A-Q3a (3x+7y even) or 18A-A-Q2c (x²+y² even) |
| R06 | C06 | שקילות מול סדר, וספירה | שקילות מול סדר חלקי, ספירה לפי צורת חלוקה, פעולות | – | equivalence that is also a partial order (=identity); partitions of 5 by shape 3+1+1 | 23A-B-Q1b (union of two eq. relations) or 18A-B-Q2c part 2 |
| R07 | C07 | בוס: שאלות מבחן אמיתיות | הוכחה חשבונית, חלוקות, \|R\|, הפרכה | boss | walkthrough of 2–3 exam questions | 22A-B-Q3a (9x+5y even), 19A-B-Q3b (pairs containing a, cases), 18B-A-Q3c (x²+y even) — whichever earlier videos did not take |

## number_theory (N)

| Video | Level | Title | Goal | Boss | Worked examples | Exam anchor |
|---|---|---|---|---|---|---|
| N01 | C01 | שאריות וצמצום חזקות | שארית ע"י החלפת איברים, שליליים, מחזור חזקות | – | 47·58+9 mod 6; −23 mod 6; 3¹⁰⁰ mod 10 | original בסגנון מבחן |
| N02 | C02 | משפט פרמה הקטן | מתי מותר להפעיל ומה מתקבל | – | 3¹⁶ mod 17; why 17¹⁶ mod 17 ≠ 1 | 18A-A-Q3a(1) (f(3)+f(5)) |
| N03 | C03 | צמצום מעריך מודולו p−1 | חזקה גדולה, סכום חזקות | – | 3²⁰⁰ mod 11; 2⁵⁰+5⁵⁰ mod 7 | 22A-A-Q5c ((36¹⁵+8⁶⁰+47) mod 31; version sibling of a quiz item: check, else original) |
| N04 | C04 | הראו ש-p מחלק חזקה פחות 1 | p∣Xᵉ−1 דרך (Xᵏ)ᵖ⁻¹ | – | 11∣2⁵⁰−1; 17∣3⁶⁴−1 | original בסגנון מבחן |
| N05 | C05 | משפט וילסון ועצרת | שארית של עצרת, איזה ראשוני מחלק עצרת | – | 16! mod 17, 15! mod 17; 18!+3 mod 19 | 18A-A-Q3a(4) or original |
| N06 | C06 | פונקציית אוילר | φ(n) מפירוק, משפט אוילר | – | φ(72), φ(pq) with numbers; 3^φ(20) mod 20 | 19S-A-Q5a (3φ(n)=φ(3n)) or 20A-A-Q2c(2) (15∣n ⇒ 8∣φ(n)) or 20A-A-Q1b (φ(5!)) |
| N07 | C07 | ראשוני משותף ו-gcd | ראשוני שמחלק את שני הביטויים (פרמה + וילסון) | – | 23 ∣ gcd(5²²−1, 22!+1) style, original numbers | original בסגנון מבחן (all exam gcd items are quiz/boss twins) |
| N08 | C08 | בוס: שאלות אמיתיות מהמבחנים | שאלת gcd מקצה לקצה | boss | walkthrough of 2–3 exam-style parts | originals בסגנון מבחן + 26A-A-Q4c / 25A-A-Q4b / 24A-A-Q4c (primes, number_theory_gcd) |

## counting (K)

| Video | Level | Title | Goal | Boss | Worked examples | Exam anchor |
|---|---|---|---|---|---|---|
| K01 | C01 | עקרון הכפל, עקרון החיבור ומשלים | כפל, חיבור, משלים | – | license plates; words over {a,b,c,d} with at least one d | 18A-A-Q4c part (if it fits) or original |
| K02 | C02 | סדר בלי חזרות: תמורות | סידורים בלי חזרות, מקום מוגבל | – | 4-digit codes, distinct digits, first ≠ 0 | 19S-A-Q4e (even 4-digit numbers, distinct digits from {1..6}) |
| K03 | C03 | בחירה בלי סדר: תתי-קבוצות | בחירה מול סידור, תתי-קבוצות עם תנאים | – | committees with a forced member; \|B∩{…}\|=2 | 19S-A-Q3c ({1,2,3,4}∩B=∅, 7∈B) |
| K04 | C04 | פונקציות, יחסים וסדרות עולות | פונקציות, יחסים, פונקציות עולות ממש | – | f:{1..4}→{1..3}; strictly decreasing f | 19S-A-Q4b (strictly decreasing) or 19A-A-Q4b (3≤\|R\|≤5) |
| K05 | C05 | בלוקים, סמיכות וסדר יחסי | צמודים, סדר יחסי | – | block of 3 in 6; a before b before c | 20A-A-Q2a or 19S-A-Q4f |
| K06 | C06 | הכלה והדחה | איחוד חופף, לא מתחלקים | – | 1..60 not divisible by 2,3,5 is quiz-like → 1..120 by 3,4,5 | 20A-A-Q3a (1..100, not by 3,5,7) |
| K07 | C07 | כוכבים וקווים: פתרונות של משוואה | פתרונות עם חסמים, מילים עד כדי סדר | – | x₁+x₂+x₃+x₄=12 with x₁≥2; multisets | 20A-A-Q5b or 18A-A-Q4c (boss 18B-A-Q4c is out) |
| K08 | C08 | סכומי בינום ו-O | סכומים בינומיים סגורים, f=O(g) | – | Σ C(n,k)3ᵏ; Σ k C(n,k) | 19S-A-Q2c (Σ C(n,k)4ᵏ, O(4ⁿ)?) or 18B-A-Q2c |
| K09 | C09 | בוס: שאלות מבחן אמיתיות | שאלת הספירה כפי שהיא במבחן | boss | walkthrough of 2–3 exam questions | 18A-B-Q4b, 20A-A-Q2b, 20A-A-Q4b, 20A-A-Q4a — whichever earlier videos did not take |
