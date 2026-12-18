# P — الـ 6 Processes (من تسجيل PCI_Processes): من إنتاج الكارت لحد الـ Dispute

> ⚠ = محتاج تأكيد أو التفريغ فيه غلط. الشرح المكتوب هنا بيرتب الكلام حسب الـ Process؛ الأمثلة (كارفور، فوري، ميزه، CIB...) من المحاضر.

## P1 — Card Production (إنتاج الكارت)
- ✅ الـ **Embossing File** (ملف الطباعة) بيطلع من **CMS** ويتبعت لـ **Printing Room** (غرفة الطباعة)، وهو ملف فيه بيانات الكارت (PAN، Name، CVV، Expiry).
- ✅ **Card Production** = تصنيع الكارت (Plastic + Chip + Print)، و**Card Personalization** = حفظ البيانات على الشيب.
- ✅ **Activation Methods** (المحاضر ذكر): من الـ ATM (Set PIN)، الـ Mobile App، الـ IVR (Voice)، الـ Call Center (Live Agent)، الفرع.
- ✅ **OTP للـ Activation**: بيتبعت للعميل على الموبايل المسجل.
- ✅ **Point of Interaction (POI)**: أي نقطة الكارت بيتعامل معاها فيزيكالياً (ATM، POS، Mobile wallet).

## P2 — Transaction (المعاملة)
- ✅ **Payment Switch** (زي Orchestrator): بيستقبل الـ Transaction من الـ POS/ATM/Online ويوزعها على الـ Core والـ CMS والـ HSM.
- ✅ **Domestic vs International**:
  - **Domestic Switch** (في مصر = Meeza/ميزة، ⚠ المحاضر قال إن الـ Switch التابع لـ CBE/EBC): بيعالج الترانزاكشن الداخلي.
  - **International Scheme** (Visa / Mastercard / Amex / JCB / Discover): بيعالج الترانزاكشن الدولي.
- ✅ **Authorization Flow**: الكارت → الـ POS/ATM → Payment Switch → HSM (فك الـ PIN) → CMS (التحقق من الكارت والـ Limit) → Core Banking (التحقق من الرصيد) → Approve/Decline → الـ Response يرجع بنفس المسار.
- ✅ **Debit vs Credit**: الـ Debit بيروح للـ Core Banking (الحساب الجاري)، الـ Credit بيتحقق من الـ Limit في الـ CMS.
- ✅ **Pending Transaction (Hold)**: الـ Core بيعمل Hold على المبلغ لحد ما الـ Settlement يتعمل؛ ده اللي بيظهر في الموبايل كـ "Pending".
- ✅ **Tokenization/Encryption في الـ Transaction**: الـ PAN بيتشفر عند الـ POS (P2PE) وبيتفك في الـ HSM عند الـ Switch.
- ✅ **Keys**: كل Component عنده Key خاص (Terminal Master Key TMK، Pin Encryption Key PEK، Data Key DEK) — التفاصيل في ملف PIN.
- المحاضر شرح مثال كارفور: الكارت بيتعمل له Transaction على POS بتاع كارفور (متعاقد مع بنك مصر كـ Acquirer)، الـ POS بيتصل بـ Acquirer → Switch → Scheme → Issuer.

## P3 — Settlement (التسوية)
- ✅ **End of Day (EOD)**: في آخر اليوم كل Switch بيقفل الـ Day ويطلع **Settlement File**.
- ✅ **Clearing**: مقارنة الـ Transactions بين الـ Issuer والـ Acquirer والـ Scheme.
- ✅ **Reconciliation**: البنك بيقارن 3 ملفات: ملف الـ Switch الداخلي، ملف Visa، ملف Mastercard، (وملف Meeza لو موجود)، والمجموع لازم يكون **Balanced**.
- ✅ **الفرق (Difference)**: لو فيه فرق (مثال 2000 جنيه في الـ ATM Cash Reconciliation)، لازم يتحقق منه ويتوثق.
- ✅ **Settlement Schedule**: الـ Scheme بيسوّي مع البنوك كل فترة (يومي أو أسبوعي حسب العقد).
- ✅ **Security**: ملفات الـ Settlement فيها PAN → Sensitive → لازم تتشفر وتتحفظ بأمان (R03/R04).

## P4 — Chargeback (رد المبلغ)
- ✅ **Chargeback** = العميل بيطلب يرجع فلوسه بسبب Transaction مش صحيح (مثلاً اتخصم من الـ ATM ومتسحبش، أو POS اتخصم وما اشتراش حاجة).
- ✅ **Types**: (1) **ATM Cash Not Dispensed** (الـ ATM ما صرفش الفلوس)، (2) **Duplicate Transaction**، (3) **Goods Not Received**، (4) **Fraud**، (5) **Processing Error**.
- ✅ **Process**: العميل بيكلم **Call Center** → البنك بيعمل **Dispute/Chargeback Request** → البنك بيبعت الـ Request للـ Scheme عن طريق الـ Dispute System → الـ Scheme بيبعته للـ Acquirer → الـ Acquirer بيراجع (بيطلب الـ Evidence من التاجر أو الـ ATM Journal) → النتيجة.
- ✅ **ATM Journal** بيستخدم كـ Evidence (الـ Log اللي بيسجل إذا الفلوس اتصرفت ولا لأ).
- ✅ **Hold Amount (المبلغ المحجوز)**: لو الـ Chargeback اتقبل، الفلوس بترجع للعميل؛ لو اترفض، الفلوس بتفضل على الـ Issuer.
- ✅ **Chargeback Timeline**: حسب قواعد كل Scheme (⚠ مدد محددة).

## P5 — Fraud (الاحتيال)
- ✅ **Fraud Types** (المحاضر ذكر):
  - **Card-Not-Present Fraud**: الكارت اتسرق بياناته ويتعمل منه Online Transaction.
  - **Card-Present Fraud**: الكارت الفيزيكال اتسرق أو اتعمله Skimming.
  - **Account Takeover**: حد سرق الـ Account أو الـ Password.
  - **Phishing / Social Engineering**: العميل نفسه بيدي الـ OTP لحد.
  - **Impossible Travel**: عمليتين في دولتين مختلفتين في وقت قصير (مثال: البرازيل والسودان في أقل من ساعة).
- ✅ **Fraud Monitoring**: الـ Fraud System بيعمل Scoring لكل Transaction، ولو الـ Score عالي → **Block** أو **OTP** أو **Call the customer**.
- ✅ **Secure Transaction Flow**: الـ 3DS (R-3DS) بيقلل الـ Fraud في الـ E-commerce.
- ✅ **High-Risk Countries**: بعض الدول بتتعامل كـ High Risk بالـ Rules (⚠ مثال المحاضر: الهند، روسيا، الصين، أفغانستان).
- ✅ **Decline Policy**: الـ Card ممكن يتعمله **Freeze** بعد عدد محاولات معين (مثال: 3–4 محاولات).
- ✅ **Customer Verification**: البنك بيتصل بالعميل من رقم معروف، ويسأل عن آخر 4 أرقام (مش الكارت كامل).
- ✅ **Fraud Case Management**: كل Case بيتسجل وبيتعالج ويتعمل له Investigation.

## P6 — Dispute (التحدي / الاعتراض)
- ✅ **Dispute** = العميل بيعترض على Transaction (زي Chargeback بس بيكون في الـ Scheme level).
- ✅ **Pending vs Posted**: Transaction بتبقى Pending (Hold) لحد ما تتسوى؛ لو اتسوت ترجع Posted.
- ✅ **Authentication vs Dispute**: لو الـ Transaction اتعمل عليها 3DS أو OTP، الـ Dispute ممكن يترفض لأن الـ Authentication حصل (Liability Shift).
- ✅ **Disputes Process**: نفس فكرة الـ Chargeback، بيتعمل على مستوى الـ Scheme.
- المحاضر قال: "التوكنايزيشن والـ OTP بيقلل الـ Dispute لأن الـ Transaction بتتكمل بعد Authentication آمن".

## P7 — مراجعة سريعة (Summary)
1. **Card Production**: Embossing File → Printing → Activation.
2. **Transaction**: Card → POS/ATM → Switch → HSM → CMS → Core → Response.
3. **Settlement**: EOD → Clearing → Reconciliation (3 ملفات).
4. **Chargeback**: Customer → Call Center → Scheme → Acquirer → Evidence (ATM Journal).
5. **Fraud**: Monitoring → Scoring → Block/OTP → Investigation.
6. **Dispute**: Authentication عامل Liability Shift.
