# C — الكروت والـ ATM والـ HSM والـ PIN (من منظور PCI DSS)

> ⚠ = محتاج تأكيد أو التفريغ فيه غلط. ✅ = متراجع (أو معروف من PCI DSS/PIN standards — لازم مراجعة الـ PDF).
> ملاحظة: الـ PIN بالتفصيل (Format 0، TMK، TPK، PVV، DUKPT، Master/Session) متغطي في **ملف PIN الكامل** (PCI_PIN_Lecturer_From_Master.pdf) — هنا التركيز على الـ PCI DSS وربطه بالكروت والـ ATM والـ HSM.

## C1 — تصنيع الكارت (Card Production)  [PCI_Recording_CardProduction_Personalization]
- ✅ الـ **Card Product** مش بس البلاستيك؛ ممكن يكون: كارت بلاستيك، Titanium، Sticker، Bracelet، Watch، أو أي Device فيه **NFC/EMV chip**.
- **خطوات تصنيع الكارت (Manufacturing)**:
  1. **Pre-press**: تصميم الكارت (الـ Artwork بتاع البنك) وعمل Printing Plates للوجه والظهر.
  2. **Printing**: الطباعة على الشيتس (Front & Back).
  3. **Lamination (الكبس)**: الطبقات بتتجمع بالحرارة والضغط (Core sheet + Transparent overlays + Magnetic stripe).
  4. **Cutting (القص)**: بالـ Guillotine لإنتاج كروت منفصلة.
  5. **Hot Stamping**: إضافة الـ Holograms وخانة التوقيع.
  6. **Milling (فتح مكان الشيب)**: عمل Hole لتركيب الـ Chip Module.
  7. **Chip Embedding**: تركيب الشيب.
  8. **Stress Testing**: اختبار الكارت (ما ينكسرش، الشيب ما يطلعش).
- ✅ **Audit Trail**: كل حاجة متتبعة بالتفصيل: كام شيت دخل، كام اتطبع، كام اتلف، كام رجع (Return). الـ Sheets المطبوعة جزئياً أو كلياً بتعتبر **Highly Sensitive** وبتتخزن في **Work-in-Progress Room** مقفولة لحد ما تخلص.
- ✅ المحاضر ذكر إن في **3 مصانع** في مصر متخصصين في تصنيع الكروت (⚠ عدد تقريبي من المحاضر).
- ✅ **Card Production** بيدخل في الـ Scope لو الـ Card Data (الـ PAN) موجود في الـ Facility.

## C2 — Pre-personalization و Personalization (Chip)
- ✅ **Pre-personalization**: إعداد الشيب بالـ Application الأساسي (Keys، Applets، Software) قبل ما ياخد بيانات العميل. بيتم في **HSM / Secure Environment**.
- ✅ **Personalization**: إضافة بيانات العميل للشيب (PAN، Expiry، Name، Keys للـ Cryptogram).
- ✅ الـ **Keys** اللي بتتحط في الشيب (زي الـ ICC Master Key) بتتولد وتتوزع بـ **Key Ceremony** (Dual control، Split knowledge — زي R03).
- المحاضر قال: الـ **Personalization Data** (مثل PIN Block أو الـ PIN Offset) لازم يتعامل معاه كـ SAD لو فيه أي حاجة حساسة.

## C3 — Embossing و Mailing (الطباعة البارزة والتوصيل)  [من التسجيلات]
- ✅ **Embossing**: الطباعة البارزة للـ PAN والاسم والـ Expiry على وجه الكارت.
- ✅ **Mailing (التوصيل)**: الكارت بيتبعت بـ Courier أو Secure Courier، والـ PIN **ممنوع يتبعت مع الكارت في نفس الظرف** (بيتبعت منفصل، أو بيتولد في الـ ATM/PIN Mailer).
- ✅ **Secure Courier** (⚠ المحاضر قال "شركة نقل معتمدة"): لازم يكون عنده Tracking وLogging.

## C4 — Delivery و Activation  [Delivery_Activation_ATM_Journal_ISO8583]
- ✅ **Activation**: العميل بيعمل Activation (من الـ App أو الـ ATM أو الـ Call Center) وبيغير الـ PIN.
- ✅ **ATM Journal**: الـ ATM بيكتب Log (Journal) لكل ترانزاكشن؛ ✅ الـ Journal لازم ما يكتبش الـ PAN الكامل ولا الـ PIN ولا الـ CVV.
- ✅ **ISO 8583**: بروتوكول رسائل الـ Card Transactions. Message types: 0100/0110 (Authorization)، 0200/0210 (Financial)، 0400/0410 (Reversal)، 0800/0810 (Network Management).
  - الـ DE 2 = PAN، الـ DE 52 = PIN Block.
- ⚠ الـ Response Codes المعروفة: 00 (Approved)، 51 (Insufficient funds)، 55 (Incorrect PIN)، 14 (Invalid card number).

## C5 — الـ ATM Reconciliation و الـ Networks  [ATM_Reconciliation_Networks_Meeza_Visa_Mastercard]
- ✅ الترانزاكشن المحلية (Domestic) بتتعدى على **Domestic Switch** (زي **Meeza** في مصر) مش على Visa/MC، لو الكارت محلي والـ ATM محلي.
- ✅ الترانزاكشن الدولية (International) بتتعدى على **Visa/Mastercard/Amex** عن طريق **Scheme**.
- ⚠ المحاضر ذكر إن **Aman/Meeza/Fawry** كـ Switch أو Processor في مصر (تفاصيل تأكيد).
- ✅ **Reconciliation** = مطابقة: الـ Bank بيحمّل ملفات الترانزاكشنات من الـ Network (Visa Base، Mastercard File Express، Meeza Portal) ويقارنها بالـ Journal من الـ ATM/Core Banking.
- ✅ الملفات دي **Sensitive** (فيها PAN) → لازم تتشفر، وتتحكم فيها Access Control، وتتحفظ بشكل مؤمن، وتتمسح بعد Retention.
- ✅ **Core Banking** بيدخل في الـ Scope لو بيتعامل مع Card Data أو متصل بالـ Switch.

## C6 — EMV Data Preparation (تحضير بيانات الشيب)  [PCI_Recording_EMV_DataPrep_Embossing_Personalization]
- ✅ **EMV Data Preparation**: قبل الـ Personalization، لازم تتجهز:
  1. بيانات العميل (PAN، Name، Expiry).
  2. الـ Cryptographic Keys للشيب (مشتقة من الـ **KMC**).
  3. الـ Application Data.
- ✅ **الـ Output**: ملف (**Embossing File** / **Personalization File**) فيه Records؛ كل Record فيه: كارت، اسم، PAN، CVV، Expiry، Initial Keys، Shipping Address (لو موجود).
- ✅ الملف ده بيطلع من **CMS (Card Management System)** وبيروح للـ **Personalization System**.
- ✅ **Data Preparation vs EMV Data Preparation**: الأولى = إعادة تنسيق الملف (بدون Crypto)، والتانية = بتعمل Crypto (Keys) — المحاضر قال إن الأولى ممكن تتعمل على كروت غير الـ Chip.
- ✅ **Scope**: الـ Data Preparation بيدخل في الـ **Card Production Assessment** لو اتعمل عند Card Production Vendor (Card Personalization Center / Bureau) على حساب بنوك. لو اتعمل عند البنك نفسه، بيكون خارج الـ Card Production Assessment (بس في الـ Scope العام).
- ✅ **Personalization Center**: المكان اللي بيحط فيه البيانات على الكارت (Chip + Magnetic + Embossing)؛ لازم يكون **Secure Room** وفيه Access Control.

## C7 — Pre-personalization و الـ KMC و Initialization للـ HSM  [PCI_Recording_HSM_Init_LMK_KeyCeremony_KMC]
- ✅ **HSM Initialization** (أول تشغيل): بيتعمل Load للـ **Local Master Key (LMK)** على الـ HSM. ✅ كل HSM ليه **LMK مختلف**.
- ✅ **LMK** بيتحمل على **Smart Card** (Smart card storage)، أو عن طريق **Remote Terminal** (Certificate-based).
- ✅ **KMC (Master Personalization Key)**: بيتحمل على الـ HSM مع الـ Identifier والـ Version. منه بتتولد **KMC-ENC، KMC-MAC، KMC-DEC** (initial personalization keys) اللي بتتخزن في الـ Chip Lock لحد ما تتحمل بيانات العميل.
- ✅ **Pre-personalization** ممكن يتعمل بواسطة **Card Manufacturer** أو **Card Personalizer**، وممكن يكونوا منفصلين.
- ✅ **Inline Pre-personalization**: الـ Personalization Machine بيعمل الخطوة دي مباشرة قبل الـ Personalization.

## C8 — Key Ceremony (حفل إنشاء المفاتيح)  [من نفس التسجيل]
- ✅ **Key Custodians**: 3 أشخاص من 3 أقسام مختلفة (Finance، Legal، HR، Security). ✅ ما يرفعوش تقاريرهم لنفس المدير (Independence).
- ✅ **Key Components**: كل شخص بيدخل **Component** (هيكس) على الـ HSM عن طريق Smart Card؛ الـ Components بتتحمل بالـ XOR عشان تنتج الـ Master Key.
- ✅ **Dual Control / Split Knowledge**: مفيش شخص واحد يعرف الـ Key كاملاً؛ ممكن البنك يطلب **2 من 3** أو **3 من 5** (حسب الـ Policy).
- المحاضر قال: الـ Key Ceremony لازم يتعمل بحضور **Witnesses** ويتوثق (Minutes).
- ✅ **Key Check Value (KCV)** بيتحسب بعد كل Load عشان يتأكد إن الـ Key صح.
- ⚠ المحاضر قال إن "الـ Policy بتحدد عدد الـ Components" — ده مش رقم ثابت في المعيار.

## C9 — الـ Core Banking و الـ Switch و الـ HSM (البنك من جوه)  [PCI_Recording_CoreBanking_Switch_HSM_PINBlock + ProductCert_LMK_Switch_CMS_Fraud]
- ✅ **Core Banking (Core Ledger)**: النظام المحاسبي اللي فيه كل الحسابات (عميل، فرع، ATM، POS). أمثلة المحاضر: Finacle/T24/Flexcube (⚠ أسماء المحاضر مش مؤكدة).
- ✅ **Switch**: بيوزّع الترانزاكشنات بين ATM/POS والـ Core والـ CMS والـ HSM. ممكن يكون Switch واحد أو أكتر (Debit / Credit / ATM / POS).
- ✅ **HSM (Hardware Security Module)**: جهاز أمني بيعمل التشفير وبيتعامل مع الـ PIN والـ Keys. ✅ الـ Keys بتتخزن فيه ومش بتطلع Clear Text.
- ✅ **PIN Block**: الـ PIN بيتحول لـ PIN Block وبيتشفر في الـ HSM؛ الـ PIN Block **ممنوع يتخزن** بعد الـ Authorization (زي SAD).
- ✅ **PVV / Offset**: بيتحسبوا في الـ HSM وبيتخزنوا لو لازم (زي R03).
- ✅ **CMS (Card Management System)**: بيدير الكارت (تغيير الـ Limit، Block/Unblock، Activation، Replace). ✅ CMS بيدخل في الـ Scope لو بيخزن PAN.
- ✅ **LMK (Local Master Key)**: المفتاح الجذري داخل الـ HSM؛ **أخطر Key في البنك**؛ لو اتكشف، كل الـ Keys اللي متشفرة بيه بتتكشف.
- ✅ **Key Hierarchy**: LMK → TMK (Terminal Master Key) → PIN Key / Data Key → ... (التفاصيل في ملف PIN).
- ✅ **Key Management**: الـ LMK بيتحكم فيه بـ **Dual Control** (3 أشخاص من 3 أقسام، زي C8).
- ✅ **Standard**: PCI PIN Security Requirements (17 Requirements — ⚠ المحاضر قال 17 في PIN) + PCI DSS Requirement 3.
- المحاضر شرح: الـ **Switch** والـ **HSM** والـ **CMS** كلهم في الـ Scope لو بيتعاملوا مع Card Data.
- ✅ **Fraud System**: بيتعمل Real-time monitoring على الترانزاكشنات، وممكن يوقف الكارت.

## C10 — الـ E-commerce و Payment Gateway و Acquiring  [PCI_Recording_Meeza_Certificate_eCommerce_PaymentGateway_Tokenization]
- ✅ **Card Not Present (CNP)**: الشراء أونلاين؛ الكارت مش في إيد التاجر. بيعدي على **Payment Gateway (PG)**.
- ✅ **Payment Gateway**: الـ "Door" اللي بيدخل منه الـ Transaction؛ البنك ممكن يكون عنده PG أو يعمل **Outsourcing** (زي Paymob / Fawry / Hyperpay / Visa Checkout) ⚠ (أمثلة المحاضر).
- ✅ **Merchant Acquiring**: كل بنك (Acquirer) بيتعاقد مع Merchants؛ الـ Merchant بيكون متعاقد مع البنك الـ Acquirer، والفلوس بتروح للـ Acquirer. (مثال المحاضر: كارفور متعاقد مع بنك مصر → الـ POS والـ PG بتاعه يتبع بنك مصر).
- ✅ **E-commerce Card Data Flow**: العميل → Website/Mobile App (الـ Merchant) → **PG** (بيشفر الـ PAN) → Acquirer → Scheme → Issuer.
- ✅ **Tokenization**: بديل للـ PAN؛ بيستبدل الـ PAN بـ **Token** ويتخزن الـ Token بدل الـ PAN. ✅ الـ Token = Non-sensitive، لو اتسرق مش هيفيد.
  - **Apple Pay / Google Pay / Samsung Pay**: بيستخدموا Tokenization (Device Account Number DAN أو Payment Token)، والـ PAN الحقيقي مش بيتبعت للـ Merchant.
  - ✅ الـ **Token Service Provider (TSP)** بيعمل التوكنايزيشن (Visa Token Service، Mastercard MDES).
- ✅ **Card-on-File / Stored Card**: لو الـ Merchant بيحفظ الكارت، لازم يبقى Tokenized.
- ✅ **Online Enablement**: البنك ممكن يفعّل أو يقفل الـ Online Transactions على الكارت (من الـ CMS).
- ✅ **Scope**: الـ PG والـ Switch والـ 3DS Components والـ Core Banking لو بيتعاملوا مع PAN → في الـ Scope، والـ Tokenization بيقلل الـ Scope.
- ✅ **Merchant Management Department** (في البنك): بيتعامل مع العقود والتجار.

## C11 — Card Routing و الـ BIN  [PCI_Recording_Card_Routing_BIN_Segmentation_Data_Discovery_Pentest_Tokenization_Apple_Google]
- ✅ **BIN (Bank Identification Number)**: أول 6 أرقام من الـ PAN؛ بتحدد البنك المصدر (Issuer).
- ✅ **Routing**: الـ Switch بيقرأ الـ BIN ويحدد لو الكارت **Domestic** (بنك محلي) ولا **International**؛ لو Domestic بيبعت للـ Domestic Switch، لو International بيبعت للـ Scheme.
- المحاضر شرح مثال: كارت CIB (بنك CIB) على ATM بنك مصر → الـ Switch بيشوف الـ BIN → بيروح للـ Domestic Switch (Meeza) → بيوصل للـ Issuer عن طريق CIB.
- ✅ **CDE vs Non-CDE vs Out-of-Scope** (زي R01): الـ Switch مع الـ Card Data = CDE؛ الـ Network segment اللي بيكلمه بدون داتا كارت = Non-CDE/Connected; باقي الشبكة = Out-of-Scope.
- ✅ **Data Discovery (Card Data Scan)**: بيتعمل على Database (Schema → Tables → Columns) وعلى الـ File Shares، ويدور على الـ PAN (Luhn valid 16 digits)، والنتايج بتتسجل في Excel.
- ✅ **Hidden Files**: المحاضر نصح إن الـ Scan يشوف الـ Hidden Files كمان (مش بس الظاهرة).
- ✅ **Penetration Test Types**: 
  - **Black Box**: المهاجم بيعرف الـ Public IP بس.
  - **Gray Box**: بيعرف Username/Password (معلومات محدودة).
  - **White Box**: بيعرف كل حاجة (IP، Architecture، Credentials).
- المحاضر قال: الـ **Pentest** ما ينفعش يبقى Black Box بس، لازم يعمل Authentication عشان يغطي الـ Internal.
- ✅ **Secure Delete (Wipe)** vs **Normal Delete**: الـ Normal Delete بيفضل الداتا موجودة (Recovery Tools تسترجعها)؛ الـ Secure Delete بيمسحها نهائياً (Overwrite).
- ✅ **Tokenization و Apple/Google Pay**: مرتبط بـ C10.

## C12 — الـ Delivery و الـ Activation و الـ Third-party Courier  [PCI_Recording_Delivery_Activation_ATM_Journal_ISO8583]
- ✅ **Courier / Third-party Delivery**: الكارت بيتبعت بـ شركة Courier (زي Aramex أو ABS ⚠ أمثلة المحاضر). الـ Courier بيعتبر **Third-Party Service Provider (TPSP)**:
  - لازم يكون **PCI Compliant** (AOC).
  - أو يتعمل له **Audit** من الـ Entity.
  - ✅ الـ Card اللي بيتبعت ما ينفعش يتفتح أو يتقرأ داخل الـ Courier (Tamper-evident envelope).
- ✅ **Returned Card (الكارت المرتجع)**: لو الكارت ماتسلمش، لازم يتعمل له **Process** واضح (يترجع للفرع ويتحفظ في Secure Area زي R09).
- ✅ **Activation Methods** (المحاضر ذكر أمثلة): SMS على رقم الموبايل، ATM، Call Center، أو الـ App. ✅ الـ Activation بيكون عن طريق **Identity verification** (الـ Last 4 digits + OTP).
- ✅ **ATM Journal**: بيتسجل فيه كل الـ Transactions؛ لازم ما يحتويش PAN كامل (Masked).
- ✅ **ISO 8583 Flow**: On-us (الكارت بتاع البنك على ATM بتاعه) vs Off-us (كارت بنك تاني على ATM بتاعي).
- المحاضر شرح الـ **On-Us vs Off-Us**:
  - **On-Us**: الكارت والـ ATM من نفس البنك → الـ Switch بتاع البنك بيعالج الـ Transaction داخلياً.
  - **Off-Us**: الكارت من بنك تاني → الـ Switch بيبعت للـ Domestic Switch أو Scheme.
- ✅ **Legacy Systems و Risk**: لو فيه Legacy System (مش بيتعمله Patch)، لازم يتعمل له **Compensating Control** (زي R01 و R02).
- ✅ **Support Contract**: لو السيستم مش بيتدعم من الـ Vendor، لازم يتعمل له Risk Acceptance.

## C13 — Authorization و Legacy Systems و Capacity  [PCI_Recording_Risk_Capacity_Dependencies_Authorization_Legacy_Systems]
- ✅ **Minimum Capacity (السعة الدنيا)**: الـ Switch/HSM لازم تتحسب ليه Capacity Planning (عدد الـ Transactions في الثانية)؛ لو الـ Capacity وصلت الحد، الـ Transactions بتتعطل (Availability = Risk).
- ✅ **Dependencies**: كل Component بيعتمد على أكتر من حاجة (Switch يعتمد على HSM والـ Core والـ CMS). لازم يتعمل **Dependency Map** وتحديد Impact.
- ✅ **Reconciliation Failure**: لو الـ Reconciliation مش متطابق، لازم يتحقق منه ويتوثق (Risk Ranking).
- ✅ **Authorization Legacy**: المحاضر قال إن فيه أنظمة Legacy (زي HP Non-Stop أو AS/400) ممكن تكون في الـ Scope، ولازم يتعمل لها Hardening + Monitoring + Compensating control لو مش بتتحدث.

## C14 — Settlement و الـ EOD Files  [PCI_Recording_Settlement_Reconciliation_EOD_Files_Business_Process]
- ✅ **End of Day (EOD)**: الـ Switch بيقفل الـ Day ويطلع ملفات (EOD Files) فيها كل الـ Transactions.
- ✅ **Settlement File**: بيتبعت للـ Scheme (Visa/MC) أو للـ Domestic Switch عشان يتسوى المبالغ بين البنوك.
- ✅ الـ EOD Files فيها PAN → **Sensitive**: لازم تتشفر في النقل (R04) وفي التخزين (R03) وتتحكم فيها Access Control.
- ✅ **Reconciliation** بيتعمل بين الـ EOD File والـ Core Banking Ledger.

## C15 — الـ CIA و الـ AAA و الـ Observability و NTP  [PCI_Recording_Stop_Card_CIA_AAA_Observability_NTP]
- ✅ **CIA Triad**: Confidentiality (السرية)، Integrity (السلامة)، Availability (التوافر).
- ✅ **AAA**: Authentication (إثبات الهوية)، Authorization (الصلاحيات)، Accounting (التسجيل).
- ✅ **Observability**: مراقبة الـ Systems بالـ Metrics والـ Logs والـ Traces؛ مرتبط بـ R10.
- ✅ **NTP**: كل الـ Systems لازم تتزامن الوقت (R10.6).
- ✅ **Stop Card (إيقاف الكارت)**: لما الكارت يتبلّغ عنه سرقة، الـ CMS بيقفله فوراً (Block) والـ Call Center يتعامل مع الطلب.
