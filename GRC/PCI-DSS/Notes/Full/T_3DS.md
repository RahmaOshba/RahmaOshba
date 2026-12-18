# T — 3-D Secure (3DS) والتحقق الإلكتروني للدفع (E-commerce)

> ⚠ = محتاج تأكيد أو التفريغ فيه غلط محتمل. ✅ = متراجع (أو معروف من المواصفات العامة لـ EMVCo 3DS — لازم مراجعة الـ EMVCo spec الرسمي قبل الاعتماد).
> المصادر: 14 تسجيل 3DS + ويتضمن Part1 لـ Part13 (+ الـ Whiteboard + الـ Data Matrix). ⚠ أسماء الميرشنت وبوابات الدفع اتشالت في التسجيلات.

## 1 — ليه الـ 3DS موجود (الفكرة)
- المحاضر قال: الكارت الـ Physical (POS/ATM) الـ CVV مش مطلوب، لكن في **E-commerce** (أونلاين) الكارت مش في إيد التاجر؛ فالبنك (Issuer) عايز يتأكد إن اللي بيدفع هو **صاحب الكارت**.
- الـ 3DS بيضيف **Authentication Layer** قبل الـ Authorization العادية.
- الترتيب:
  1. **Authentication**: إثبات إن اللي بيدفع هو صاحب الكارت (OTP أو Biometric أو Frictionless).
  2. **Authorization**: الموافقة المالية على الترانزاكشن (زي الـ POS).

## 2 — الـ 3 Domains (المحاضر شرحهم)
- **Acquirer Domain**: الميرشنت (التاجر) + بنكه (Acquirer) + الـ Payment Gateway.
- **Interoperability Domain**: الـ Card Scheme (Visa/Mastercard/Amex)، اللي بيوصل بين الـ Acquirer والـ Issuer.
- **Issuer Domain**: البنك المصدر للكارت (Issuer) + الـ ACS.
- المحاضر قال: الـ Issuer مش هيعرف إن الكارت ده بتاع الشخص ده غير لما الريكوست يوصله.

## 3 — المكونات (Components)
| المكون | مكانه | الوظيفة |
|---|---|---|
| **3DS Client (3DS Requestor/Browser)** | تليفون/براوزر اليوزر | بيفتح صفحة الدفع |
| **3DS Server (3DS Requestor Server)** | عند الميرشنت أو السيرفيس بروفايدر | بيبعت ريكوست الـ Authentication |
| **DS (Directory Server)** | عند الـ Card Scheme (Visa/MC/Amex) | بيوجه الريكوست للـ Issuer الصح |
| **ACS (Access Control Server)** | عند الـ Issuer | بيعمل الـ Authentication الفعلي (OTP، Challenge) |
- المحاضر قال: الـ DS مش اختصار "Domain Server"؛ هو Directory Server (حسب الـ Spec).
- المحاضر شرح إن الـ 3DS Server ممكن يكون عند **Service Provider** (زي بوابة دفع)، مش شرط عند التاجر.

## 4 — السيناريو العملي (زي ما المحاضر شرحه)
1. المستخدم بيدخل صفحة الدفع، يدخل رقم الكارت، ويدوس **Pay**.
2. الـ 3DS Server بيبعت ريكوست للـ DS.
3. الـ DS بيحدد الـ Issuer من الـ BIN (أول أرقام الكارت) ويوجه الريكوست للـ ACS.
4. الـ ACS بيقرر:
   - **Frictionless**: مفيش OTP (لأن الـ Risk منخفض).
   - **Challenge**: بيطلب OTP أو Biometric.
5. نتيجة الـ Authentication بترجع للـ Merchant، والـ Authorization بتتعمل بعدها.

## 5 — نوعين من الـ Authentication
- **Frictionless Flow**: الـ ACS بيوافق من غير ما يسأل اليوزر (Risk منخفض).
- **Challenge Flow**: الـ ACS بيطلب تحقق إضافي (OTP، Password، Biometric).
- المحاضر قال: الـ Issuer هو اللي بيقرر، بناءً على **Risk-Based Authentication** (RBA).

## 6 — الـ Risk-Based Authentication (RBA)  [Part2]
- المحاضر ذكر إن الـ Issuer بيستخدم **inputs** زي:
  - **Device** (الجهاز: موديل، IP، Fingerprint).
  - **Location** (الموقع الجغرافي).
  - **Velocity** (عدد الترانزاكشنز في فترة قصيرة).
  - **Behavior** (السلوك المعتاد لليوزر).
  - **Merchant Category** (نوع التاجر).
  - **Amount** (المبلغ).
- لو الـ Risk عالي → Challenge؛ لو منخفض → Frictionless.

## 7 — Authentication Request / Response (Part5 / Part6)
- الـ 3DS Server بيبعت **AReq** (Authentication Request) للـ DS → ACS.
- الـ ACS بيرد بـ **ARes** (Authentication Response).
- في حالة Challenge: الـ ACS بيبعت **CReq** (Challenge Request) للـ Browser، واليوزر بيدخل OTP.
- الـ **CRes** (Challenge Response) بيرجع بالنتيجة.
- المحاضر قال: الـ OTP بيتبعت بـ SMS أو App أو Email.
- **Result Request (RReq / RRes)**: بيتبعت بعد الـ Challenge للتأكيد النهائي.

## 8 — Authentication Result Codes (Part7)
- المحاضر ذكر حالات:
  - **Y (Authenticated)**: نجح.
  - **N (Not Authenticated)**: فشل.
  - **U (Unable to Authenticate)**: مقدرش يتحقق (مشكلة تقنية).
  - **A (Attempted)**: حاول بس مش كامل.
  - **R (Rejected)**: الـ Issuer رفض.
- ⚠ المحاضر ربط الـ Result بالـ Authorization: "لو Y → أكمل الـ Authorization؛ لو N أو R → ارفض".
- ⚠ الـ U مش مطلوب يتفشل دايماً؛ ممكن يتعمل Fallback أو Liability Shift حسب الـ Scheme.

## 9 — Authorization (Part8)
- بعد الـ Authentication الناجح، الـ Merchant بيبعت الـ **Authorization Request** للـ Acquirer → الـ Scheme → الـ Issuer.
- الـ Issuer بيتحقق من: الرصيد (Balance)، الـ CVV (Card Verification Value، ⚠ اللي المحاضر قال إنه مطلوب هنا عشان الـ E-commerce)، والـ Limits.
- الـ Approval بيرجع (Approved / Declined).

## 10 — Payment Gateway و Thresholds (Part9)
- المحاضر شرح إن **Payment Gateway** بيعمل Routing، وفيه **Thresholds** (حدود) على المبالغ والمحاولات.
- الـ Settlement بيحصل بعدها (التسوية بين الـ Merchant والـ Acquirer).
- ⚠ الأرقام والـ Thresholds اللي ذكرها المحاضر مثال.

## 11 — Timeout و Retry و URL Expiry (Part10)
- المحاضر قال إن الـ Challenge له **Timeout** (مدة زمنية)؛ لو اليوزر ما ردش، الـ Transaction بتفشل.
- الـ **Retry** مسموح بعدد محدود.
- الـ **URL** اللي بيتبعت في الـ Challenge له **Expiry** (انتهاء صلاحية) لتجنب الـ Replay.
- ✅ الـ URL لازم يكون **Unique** لكل Transaction.

## 12 — OTP و Logs و VPN و HSM (Part11)
- ✅ الـ **OTP** لازم يكون One-time ومحدد بمدة صلاحية.
- ✅ الـ OTP **ممنوع يتخزن** في الـ Logs (زي الـ SAD).
- ✅ الـ Communication بين الـ Components لازم يتشفر (TLS أو VPN).
- ✅ الـ **Keys** للـ 3DS (زي مفاتيح الـ Signing) لازم تتخزن في **HSM**.
- المحاضر قال: الـ Audit Findings ممكن تتعمل على الـ OTP Logs لو لقيت OTP متخزن.

## 13 — الـ 3DS SDK (Part12)
- الـ **3DS SDK** هو مكتبة بتتحط في تطبيق الموبايل (Mobile App) بدل المتصفح.
- ✅ الـ SDK بيجمع **Device Information** (زي Device ID، OS، Screen) وبيبعتها للـ 3DS Server.
- ✅ الـ **Public Keys** بتاعة الـ SDK لازم تتحمي.
- ✅ الـ **Storage** للـ Device Info لازم يكون مشفر، والـ Permissions لازم تتحدد (ما تستخدمش Permissions زيادة).
- المحاضر ذكر **PCI 3DS Data Matrix** (جدول بيوضح إيه الداتا اللي بتتبعت في كل Message).

## 14 — الـ Data Matrix و الـ Scope (Part12 / Part13)
- المحاضر قال: الـ **PCI 3DS Data Matrix** بيوضح إيه الـ Data Elements، ومين بيشوفها، وهل هي SAD ولا لا.
- ✅ الـ 3DS Server و الـ ACS لازم يبقوا جوه الـ **Scope** لو بيستلموا أو بيعالجوا Card Data.
- ✅ الـ **In-transit encryption**: كل الـ Communication لازم يتشفر بـ **TLS 1.2+** (المحاضر قال كده في Part13).
- المحاضر ذكر **Cipher Suites** لازم تكون Strong.
- المحاضر قال: الـ **VPN Keys** بين الـ Components لازم تتراجع.
- ⚠ الـ **Settlement** بيدخل في الـ Scope كجزء من الـ Payment Flow.

## 15 — Standards و Components (Part3)
- المحاضر ذكر **PCI 3DS Standard** (PCI 3DS Core Security Standard) كـ Standard منفصل عن PCI DSS.
- ✅ الـ 3DS Components (الـ 3DS Server، الـ DS، الـ ACS، الـ SDK) لازم تتقيم بـ **PCI 3DS Core Security Standard** (لو ده الـ Scope).
- المحاضر قال: الـ **Directory Server** عند الـ Scheme، والـ **ACS** عند الـ Issuer، والـ **3DS Server** عند الـ Merchant أو Service Provider.

## 16 — Card Ranges و Registration (Part4)
- ✅ الـ **Card Ranges** (نطاقات الـ BIN) لازم تتسجل مع الـ DS.
- ✅ الـ **ACS Registration**: الـ ACS لازم يتسجل مع الـ DS.
- المحاضر قال: الـ **Load Balancing** بين الـ ACS لازم يتراجع (Failover).
- ⚠ الـ Preparation Request بيتبعت قبل الـ Go-live.

## 17 — Authentication Request و Response (Part5 تفصيل)
- AReq / ARes بيحتوي على: Transaction ID، Merchant ID، Card Number (مشفر أو Tokenized)، Amount، Currency، Device Info.
- ✅ الـ **PAN** جوه الـ AReq لازم يكون مشفر أو Tokenized.

## 18 — ملخص سريع
1. الـ 3DS بيضيف Authentication قبل الـ Authorization، عشان يحمي E-commerce.
2. 3 Domains: Acquirer، Interoperability (Scheme)، Issuer.
3. 4 Components: 3DS Client، 3DS Server، DS، ACS.
4. Frictionless أو Challenge (بناءً على RBA).
5. Result codes: Y / N / U / A / R.
6. Keys في HSM، OTP ما يتخزنش، TLS 1.2+، Data Matrix.

## 19 — تفاصيل الـ Risk-Based Authentication (من Part2)
- المحاضر شرح إن الـ ACS بيحسب **الـ Risk Score** من عدة Inputs (Attributes)، وده بيتحدد إذا كان لازم OTP ولا Frictionless:
  1. **Transaction Information**: العملة والمبلغ (مثال: 200 جنيه في مصر ≠ 2000 دولار من مصر = Risk أعلى).
  2. **Request data**: موقع اليوزر، معلومات الميرشنت، الكرنسي، المبلغ، بيانات الكارت، بيانات الجهاز (Mobile/Browser).
  3. **Device Information**: الجهاز الجديد أو غير المعتاد = Risk. المحاضر مثال: تغيير التليفون → Extra Authentication.
  4. **Transaction Location**: الموقع الجغرافي المختلف عن المعتاد (مثال المحاضر: كان بيشتري من السعودية والـ Location اتغير → الـ Issuer وقف الترانزاكشن لحد ما اتأكد منه).
  5. **Merchant Information**: التاجر ممكن يكون عنده Fraud عالي.
  6. **Transaction History**: محاولات سابقة / Fraud على الكارت.
  7. **Velocity**: تكرار الاستخدام في وقت قصير = Unusual Activity → OTP إجباري.
- ⚠ المحاضر ذكر **ARQC** (Application Cryptogram) كمثال للتشفير المستخدم في الـ EMV — ده للـ Chip (Card Present)، مش مباشرة للـ 3DS.
- المحاضر قال: **الـ ACS مش لازم يكون عند الـ Issuer** — ممكن يكون عند **Service Provider** متعاقد مع البنك (دي حالة شائعة لأن مش كل البنوك عندها ACS).
- ✅ الـ **ACS** نفسه بيعتبر جزء من الـ Scope لو بيتعامل مع Card Data.
- المحاضر قال: "الـ Frictionless = الـ ACS بيوافق من غير ما يطلب OTP".

## 20 — الـ Components و الـ Communication (من Part3)
- المحاضر أعاد التعريف بمثال عملي: لما تعمل ترانزاكشن من التليفون، بيكون فيه **3 Components** بتتكلم مع بعض:
  1. **3DS Server** (عند الميرشنت أو Service Provider) — بيبعت الـ Authentication Request.
  2. **Directory Server (DS)** (عند الـ Card Scheme) — بيوصّل الريكوست للـ ACS الصح عن طريق الـ BIN.
  3. **ACS** (عند الـ Issuer أو Service Provider بتاعه) — بيعمل الـ Authentication الفعلي.
- ✅ **Communication 1**: الـ 3DS Server ↔ الـ DS.
- ✅ **Communication 2**: الـ DS ↔ الـ ACS.
- المحاضر قال: الاتصال بيتم عن طريق **TLS / Secure channel**، ومش عن طريق Public Internet بدون تشفير.
- المحاضر قال: الميرشنتات اللي ترافيكها عالي (زي [ميرشنت] في المثال) ممكن البنك يحط عليها **OTP إجباري** لكل ترانزاكشن، بغض النظر عن الـ Risk Score.
- ⚠ المحاضر ذكر إن الـ DS مش شرط يكون عند Scheme واحد، وفي **Multiple Schemes** ممكن الـ Routing يحصل بينهم.

## 21 — الـ 3DS Standards (PCI 3DS)  [Part3]
- ✅ المحاضر قال إن الـ **3DS Standard** انقسم لجزئين:
  1. **PCI 3DS Core Security Standard**: بيغطي الـ 3DS Server والـ DS والـ ACS والـ SDK (Requirements للـ Vendors والـ Operators اللي بيشغلوا الـ 3DS Components).
  2. **PCI DSS 3DS Requirements**: بتتطبق على الـ Entity اللي بتعمل E-commerce (Merchant/Service Provider) وبتستخدم 3DS، وده بيكون جزء من PCI DSS Assessment.
- ✅ **الـ Entity** اللي عندها PCI 3DS Core Security Standard Certification ممكن تحقق الـ 3DS Requirements في الـ PCI DSS بالاعتماد على الـ Certification.
- المحاضر قال: الـ **E-commerce** (Card Not Present) هو الـ Scope الأساسي للـ 3DS.

## 22 — ملاحظات عامة
- الـ 3DS **بيدخل في Scope PCI DSS** لأن بيعالج Card Data (زي الـ PAN والـ Expiry).
- المحاضر ذكر إن الـ 3DS **بيشتغل على Card Not Present Transactions** بس، مش على الـ POS أو الـ ATM.

## 23 — التسجيل (Registration) و Card Ranges (من Part4)
- ✅ **ACS Registration**: الـ Issuer بيسجل الـ **ACS** مع الـ **DS** (عند الـ Scheme)، ويبعت:
  1. **Card Ranges (BIN Ranges)** اللي الـ ACS مسؤول عنها (مثال: بنك عنده Premium Debit و Premium Credit و Gold، كل واحد ليه Range).
  2. **URL** بتاع الـ ACS.
  3. **Protocol Version** (نسخة الـ 3DS Protocol).
- ✅ الـ DS بيحفظ الـ Ranges ويوجه أي ريكوست للـ ACS الصح.
- ✅ **Card Range Update**: لما يطلع برودكت جديد، الـ Issuer بيحدث الـ Registration (مش يدوي — بيتم بـ Automation).
- المحاضر قال: **Preparation Request (PReq / PRes)**: الـ 3DS Server بيسأل الـ DS عن الـ Card Ranges اللي متسجلة، والـ DS بيرد بيها — ده بيحصل **قبل** الترانزاكشن نفسها.
- ⚠ المحاضر قال: الـ Preparation Request مش بيحصل في كل ترانزاكشن؛ بيحصل كل فترة أو عند بداية كل Session، وده بيخفف الـ Load على الـ DS.
- ✅ **Communication**: الـ 3DS Server ↔ DS بيحصل عن طريق **Secure channel (TLS)**؛ ممكن يكون عن طريق **VPN** بين الـ Service Provider والـ Scheme.
- المحاضر ذكر **Load Balancing**: الـ DS بيعمل Load balancing بين عدة ACS لنفس الـ Issuer (Failover).
- المحاضر قال إن الـ DS بيتحمل Load عالي، ولازم يتعمله Capacity Planning.

## 24 — تدفق الـ Authentication كامل (Part5 + Part6)
الترتيب الكامل (المحاضر رقمه):
1. **Initial Request / AReq**: اليوزر بيدوس Pay؛ الـ 3DS Client/Server بيبعت **Authentication Request** فيه: بيانات الكارت، الميرشنت، المبلغ، العملة، الـ Device Info، الـ Location.
2. **DS بيوجه الريكوست للـ ACS** (عن طريق BIN ↔ Range).
3. **ACS بيعمل Risk Assessment** (RBA) على الـ Inputs اللي فوق.
4. **ARes (Authentication Response)** بيرجع بواحدة من 3 حالات:
   - **Authenticated بدون OTP** (Frictionless) → الترانزاكشن تكمل.
   - **Challenge Required** (محتاج OTP) → يتبع خطوة 5.
   - **Rejected / Unable** → الترانزاكشن تتوقف.
5. **Challenge Request (CReq)**: الـ ACS بيبعت **URL** للـ Browser/App (اليوزر بيشوف صفحة "أدخل الـ OTP")، وبيطلب الـ OTP.
6. **OTP Sent via SMS**: الـ ACS (أو الـ ACS Engine) بيبعت OTP على موبايل اليوزر المسجل (⚠ 90% من الحالات SMS، والـ Time Frame للـ OTP دقيقة أو 30 ثانية).
7. **Challenge Response (CRes)**: اليوزر بيدخل OTP وبيضغط Submit؛ الـ ACS بيتحقق (Validate).
8. **Results Request (RReq)**: الـ ACS بيبعت النتيجة للـ DS.
9. **Results Response (RRes) / Acknowledgement**: الـ DS بيأكد الاستلام.
- ✅ **الترانزاكشن مش بتكمل إلا بعد Results Response** (المحاضر قال: "لازم الـ ACS يمشي، يروح الـ DS؛ ده بيقوله اكمل").
- المحاضر ذكر إن الـ Authentication **مش معناه Authorization**؛ الـ Authorization بيتعمل بعد الـ Authentication، ومش نفس الـ Message.
- ✅ **URL Uniqueness**: الـ URL اللي بيتبعت للـ Challenge لازم يكون **Unique** و**Expire** بعد مدة قصيرة.
- ✅ **OTP Time Frame**: لو الـ OTP اتأخر → Request جديدة.
- ⚠ المحاضر قال إن الـ Challenge بيحصل على **Channel منفصل** عن الـ Browser (زي SMS) عشان الـ OTP ما يتسرقش من نفس القناة.

## 25 — نتائج الـ Authentication (Part7)
- المحاضر شرح أكواد النتيجة اللي بتيجي في الـ ARes/RRes:
  - **Successful Authentication (Y)**: نجح الـ Authentication. ✅
  - **Authentication Not Successful / Not Authenticated (N)**: أي حاجة غلط (بيانات غلط، الكارت مش صح). ✅
  - **Unable to perform authentication (U)**: فيه مشكلة تقنية (الاتصال وقع) → **لازم يتعمل Retry**. ✅
  - **Authentication Processing Performed (A)**: الـ Authentication لسه شغال ومش خلص. ⚠ (المحاضر ربطها بالـ Challenge)
  - **Challenge Required**: محتاج OTP (CReq). ✅
  - **Authentication Rejected by Issuer (R)**: الـ Issuer رفض صراحة. ✅
- المحاضر قال: **Rejected 100%** غالباً معناه إن الكارت مش **Enrolled** للـ 3DS (Not Eligible)؛ الكارت لازم يتسجل (Enroll) عند الـ Issuer عشان يقدر يعمل E-commerce.
- ✅ **Not Eligible**: الكارت اللي مش Enrolled = مش مسموح له يعمل E-commerce Transaction (ده مش بس خطأ تقني).
- المحاضر قال: الـ **Debit Card** غالباً مش Enrolled بالافتراض في بعض البنوك؛ لازم تطلب من البنك Enrollment.
- ✅ الـ Results (Y/N/U/A/R/Challenge) بتتبعت للـ Payment Gateway اللي بيتابع الترانزاكشن.

## 26 — الـ Payment Gateway و الـ Authorization (Part7 / Part8)
- ✅ **الـ Payment Gateway** (البوابة) هو اللي بيوصل الـ Merchant بالـ 3DS Server أو بالـ Service Provider، وكل الترانزاكشنز بتعدي عليه.
- المحاضر سأل: هل الـ PG بيعمل **Route** ولا **Filtration**؟ ✅ المحاضر قال: **Route** (بيوجه الريكوست للـ 3DS Server الصح) + Filtration (بيفلتر حسب القواعد).
- ✅ **Authorization Request**: بيحتوي على: **PAN، CVV، Expiry Date**، المبلغ، العملة، وبيانات الميرشنت.
- ✅ **المسار**: Merchant → Payment Gateway → Acquirer → Scheme → Issuer.
- ✅ **الـ Issuer بيتأكد من**: إن الـ PAN صحيح (Valid)، إن الكارت Fund available، وإن الـ CVV صحيح (CVV بيتحقق في الـ Authorization، مش في الـ Authentication).
- المحاضر قال: الـ **CVV مش بيتخزن** بعد الـ Authorization (زي SAD في R03).
- ✅ الـ **Approval** بيتبعت بالترتيب العكسي: Issuer → Scheme → Acquirer → PG → Merchant.
