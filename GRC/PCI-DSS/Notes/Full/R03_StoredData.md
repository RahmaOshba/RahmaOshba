# R03 — Requirement 3: حماية بيانات الكارت المخزنة (Stored Account Data)

> ⚠ = محتاج تأكيد أو التفريغ فيه غلط محتمل. ✅ = متراجع في PCI DSS v4.0.1.
> المصادر: Req3_Intro ✅، Req3_SAD ✅ (الباقي: CryptoPeriod، Cryptography_Keys_Lifecycle_Courier_Encryption، GoldenRule_PVV، KeyMgmt_BitLocker، KeySharing، Masking_Encryption — لسه مش مكتوبين هنا).

## 3.0 — الفكرة العامة (من Intro)
- المحاضر قال إن الـ Requirement 3 **مش بيتعلم بالحفظ**؛ لازم **تفهم** الـ Logic: "اللي بيحفظ ما بيفهمش".
- ⚠ المحاضر قال إن في **Appendices** بعد الـ 12 Requirement (مفيش تفاصيل كاملة هنا).
- **الحاجات اللي بتتحفظ (Numbers)**: الـ Frequencies (زي كل 6 شهور) والـ Minimum Lengths (زي 12 حرف للباسورد) — بس الفهم هو الأهم.
- المحاضر قال: الـ Requirement 3 بيتكلم عن **Account Data** (بيانات الحساب): PAN (رقم الكارت) وأي Data تانية موجودة فيه.
- **الـ Account Data** موجودة في: Databases، ملفات Excel، PDF، Logs، Transaction Files، Screenshots، Backups... أي مكان.

### 3.0.1 — Requirement 3 بيتكلم عن **Storage** (التخزين) مش الـ Transmission
- ✅ Requirement 3 = Protect Stored Account Data (حماية الداتا وهي مخزنة). Requirement 4 = Transmission (وهي بتتنقل).

### 3.0.2 — Keep It to a Minimum (أقل تخزين ممكن)
- ✅ 3.2.1: Account Data storage is kept to a minimum through implementation of data retention and disposal policies, procedures, and processes.
- المحاضر شرح "**Minimum**": الداتا لازم تبقى موجودة **بس** لأغراض البزنس الضرورية ("as per business need").
- **مثال:** الـ PAN ممكن يبقى مع Settlement أو Customer Service أو Risk، لكن **مش** مع Marketing أو HR لو مش محتاجينه.
- ⚠ المحاضر قال: الـ Marketing ممكن يكون عنده Storage أقوى من الـ Settlement، ومع ذلك **مش** مسموح له بالداتا.

## 3.1 — Retention و Disposal (الاحتفاظ والإتلاف)
- ✅ **Data Retention Policy**: بتحدد **إمتى** الداتا تتحفظ ولحد إمتى.
- ✅ **Data Disposal Policy**: بتحدد **إزاي** الداتا تتمسح لما تخلص مدتها.
- المحاضر قال: Retention Period مش ليه Limit ثابت في الـ PCI؛ **كل Entity تحدد الـ Period بتاعها** (3 سنين، 5 سنين، 15 سنة...). ⚠ المحاضر قال كده بوضوح، ومفيش رقم محدد في المعيار.
- المحاضر قال: الداتا **مش لازم تتمسح بعد Retention Period فوراً**؛ لو محتاجها تقدر تجدد، بس لازم تكون محددة ومبررة.
- ✅ **Requirement 3.2.1.a/b/c** (مش متراجعة الأرقام): الـ Retention لازم تبقى محدودة للـ Business Need، وتتراجع كل 3 شهور (المحاضر قال كده).

### 3.1.1 — Disposal Methods (طرق الإتلاف)
- ✅ **Logical Data (داتا رقمية)**:
  - **Normal Delete**: مسح عادي ⚠ — المحاضر قال إن الـ Normal Delete ممكن يتسترجع بـ Tools (Recovery).
  - **Secure Delete (Permanent Delete)**: مسح نهائي؛ بيتعمل بـ Tools متخصصة (زي Secure Erase) ⚠ المحاضر قال إن ده بيتعمل بـ **Physical Wipe** للـ Disk (ده مش مطلوب في كل الحالات).
- ✅ **Physical Data (داتا ورقية أو بلاستيكية)**:
  - **Cross-cut Shredder (تقطيع متقاطع)**: المحاضر قال: الشريدر العادي (تقطيع طولي) **مش مقبول** لأن الورق ممكن يتجمع تاني.
  - **Burning (حرق)**: مقبول.
  - **Pulping / Powdering (تفتيت لمسحوق)**: ⚠ المحاضر قال كده كطريقة تالتة.
- ⚠ المحاضر قال إن في شركات (Carbon Footprint) بتعمل Compliance بيئي، ومش بيأثر على الـ PCI.

## 3.2 — الـ Sensitive Authentication Data (SAD)  [من Req3_SAD]
- ✅ 3.3.1: **SAD** (بيانات المصادقة الحساسة) مش بتتخزن **بعد الـ Authorization**، حتى لو متشفرة.
- **SAD** = Card Verification Code (CVV2/CVC2)، PIN، PIN Block، Full Track Data (Track 1 / Track 2).
- المحاضر شرح **الـ Authorization** بمثال: الـ Transaction بتبدأ من الـ POS → Acquirer → Network → Issuer. الـ Authorization بيحصل **في الرجعة** (Response)؛ مجرد ما الـ Response بيرجع بـ "Approved" أو "Success"، الـ Authorization بيكون خلص.
- المحاضر قال: الـ Transaction بتاخد **5–10 ثواني**، والـ Storage المسموح بيه للـ SAD هو **أثناء** الـ Transaction بس.
- ✅ **مش مسموح بعد الـ Authorization حتى لو متشفر**. المحاضر شرح إن ده بيفرق بين "Encrypted" و"Stored".
- ✅ **الـ PIN Block**: مش مسموح يتخزن بعد الـ Authorization حتى لو مشفر. ⚠ المحاضر قال: الـ PIN Block مش بيتخزن في الـ Issuer's DB بعد التحقق.
- ✅ **الـ CVV (Card Verification Value)**: زي الـ PIN Block، مش مسموح يتخزن بعد الـ Authorization.
- **Track 1 و Track 2**: ⚠ المحاضر قال إن الـ Track 2 هو الـ Log Data اللي فيه الـ PAN والـ Expiry وبيتخزن في الـ Logs، وده ممنوع بعد الـ Authorization حتى لو متشفر.

### 3.2.1 — Issuer Exception (استثناء للـ Issuer)
- ✅ (3.3.3) الـ Issuer (البنك اللي بيصدر الكارت) مسموح له يخزن الـ SAD لو فيه **Business Justification** موثق، وبيحطها تحت **Strong Encryption** مع Access Control.
- ⚠ المحاضر ما اتكلمش على التفاصيل الكاملة للاستثناء؛ محتاج مراجعة الـ PDF.

## 3.3 — Masking (إخفاء الـ PAN)  [من Masking_Encryption — لسه ما اتقرأش]
- ✅ 3.4.1: الـ PAN بيتعمله **Masking** لما يتعرض (Display): أول 6 وآخر 4 بس، و**Max BIN + Last Four** (6 أول أرقام BIN + آخر 4).
- (تفاصيل أكتر في تسجيل Masking_Encryption)

## 3.4 — Protecting PAN في التخزين (Render Unreadable)  [من التسجيلات]
- ✅ 3.5.1: الـ PAN لازم يتعمله **Unreadable** في أي مكان مخزن فيه، بواحدة من الطرق دي:
  - **Hashing** (One-way Hash) بـ Salt ⚠.
  - **Truncation** (قص الأرقام، زي ما اتقالت في الـ Masking).
  - **Tokenization** (استبدال الـ PAN بـ Token).
  - **Strong Cryptography** (تشفير قوي) مع Key Management.
- ✅ **Disk Encryption مش كفاية** لوحده للـ Removable Media أو Non-Removable لو فيه Access مفتوح.

## 3.5 — Key Management (إدارة المفاتيح)  [جزء من Req3 لسه بيتقري]
- المحاضر ذكر إن الـ Requirement 3.6 و3.7 بيتكلموا على الـ Keys: إنشاؤها، تخزينها، تغييرها، وإتلافها.
- ✅ **3.6.1.1 و3.7.9**: دول Requirements خاصة بالـ **Service Providers** بس.
- ✅ **Key Components**: الـ Key بيتقسم لـ Components، ولازم كل Component يكون Full Length، ومعمول **XOR** بين الـ Components.
- ✅ **Split Knowledge و Dual Control**: (Split Knowledge = كل واحد يعرف جزء بس؛ Dual Control = لازم اتنين يكونوا موجودين عشان يوصلوا للـ Key).
- المحاضر قال: الـ Dual Control لازم يتم كل **3 شهور**، يعني الـ Process بتاعته بيتراجع كل ربع سنة (Requirement 3.2.1.1 ⚠ المحاضر قال كده).

## 3.6 — Safe Deposit (الخزنة الفيزيائية)  [من Req3_SAD — بالـ Vault]
- المحاضر شرح **Vault (خزنة)** بتكون فيها الـ Components والـ Keys الفيزيائية.
- الـ Vault بيكون عليه Camera (CCTV)، ومفتاحين ⚠ (الـ Dual Control).
- المحاضر قال: "احنا الاتنين لازم نكون موجودين وقت الدخول".

## 3.7 — Data Discovery (البحث عن الداتا)  [من Req3_SAD]
- ✅ الـ **Card Data Scan** (Discovery Tool) بيتعمل على كل الـ Environment (Server + App + DB) عشان يلاقي أي PAN مخزن.
- بيتعمل **كل 3 شهور** ⚠ (المحاضر قال كده).
- الـ Results بتتراجع، والـ PAN المكتشف لازم يتمسح أو يتحمي (Masking/Encryption/Tokenization).

## 3.8 — Track 1 و Track 2 (Data)
- ✅ Track 1 و Track 2 بيتعتبروا **SAD** ومش مسموح يتخزنوا بعد الـ Authorization.
- ⚠ المحاضر قال إن الـ Track 2 بيحتوي على PAN + Expiry + Service Code + Discretionary Data.

## 3.9 — مراجعة سريعة
1. Keep it to a minimum (Business need بس).
2. Retention Policy محددة + Disposal Policy (Logical: Secure delete، Physical: Cross-cut أو حرق).
3. SAD مش بيتخزن بعد الـ Authorization حتى لو متشفر (CVV، PIN Block، Track).
4. PAN لازم Unreadable (Hash, Truncate, Tokenize, Encrypt).
5. Key Components: Full length، XOR، Split knowledge، Dual control.
6. Data Discovery كل 3 شهور.

## 3.4 (تكملة) — Masking في العرض (Display) والـ PAN Access  [PCI_Recording_Req3_Masking_Encryption]
- ✅ 3.4.1: الـ PAN بيتعمله Masking عند العرض. المحاضر شرح: **أول 6 أرقام (BIN) وآخر 4 أرقام** هما المسموح يظهروا (Max BIN + Last 4)؛ الوسط بيتخفي عشان هو اللي بيتكرر أقل؛ الأول ممكن يتكرر مع كارتات تانية كتير.
- **Business Need للـ Full PAN**: مش كل حد يشوف الـ PAN الكامل؛ بس اللي محتاجه بالفعل زي الـ Settlement أو الـ Chargeback أو الـ Fraud (الاستثناء لازم يكون موثق ومبرر).
- الـ Full PAN محتاج في حالات زي: Fraud Case، Lost/Stolen Card، Reconciliation، Chargeback.
- ✅ **Remote Access** (زي RDP أو SSH من البيت): لازم يتعمل **Technical Control يمنع النسخ (Copy/Paste) أو Relocation** للـ PAN لجهاز المستخدم.
  - المحاضر قال: الـ **DLP (Data Loss Prevention)** بيتعمل لها Install على السيرفر وبيمنع أي نسخ للداتا.
  - ⚠ المحاضر قال كمان إن الـ Email gateway (Exchange) بيحجز أي Email فيه رقم كارت (Quarantine).
  - لو محتاج تنسخ الـ PAN لسبب بيزنس (زي Visa/MC Submission)، لازم **Exception** موثق.
- ✅ **3.5.1 (Unreadable)**: الـ PAN لازم يبقى **Rendered Unreadable** في أي مكان مخزن (Anywhere it is stored)؛ المحاضر شرح الطرق:
  - **One-way Hash** (الهاش): مش قابل للعكس.
  - **Truncation** (القص): زي الماسكينج بس في الـ Database نفسها (الـ Data مش موجودة كاملة).
  - **Index Tokens** (Tokenization): استبدال الـ PAN بـ Token.
  - **Strong Encryption** (التشفير): TDE (Transparent Database Encryption) أو Application-level encryption.
- المحاضر شرح **TDE** بمثال المحفظة: الداتا بتتشفر بـ DEK (Data Encryption Key)، والـ DEK بيتخزن مشفر بـ KEK (Key Encryption Key) جوه محفظة (Wallet) محمية بـ Password.
- ✅ **Application-Level Encryption**: الـ Application بتشفر الداتا في الميموري قبل ما تتكتب، وبتفكها لما تحتاجها. ⚠ المحاضر قال إن ده بيأثر على الـ Performance.
- المحاضر ذكر إن Oracle بيدعم TDE على مستوى الـ Tablespace والـ Column والـ Database؛ MySQL وPostgreSQL بيدعموا بطرق مختلفة؛ MongoDB ما بيدعمش ده (⚠ قال المحاضر).
- ✅ الـ Oracle Wallet: Password بتاعه بيتعامل كـ Key Encryption Key؛ الـ Keys بتتولد تلقائي.
- ✅ **Column/Tablespace Level**: لازم الـ Configuration تبقى مؤكدة إنها بتشفر الـ Columns اللي فيها PAN.

## 3.6 — Key Management (الـ Lifecycle)  [PCI_Recording_Req3_Cryptography_Keys_Lifecycle_Courier_Encryption]
- المحاضر قال: الـ Requirement 3 بيتكلم على تشفير الداتا **at rest** (المخزنة)؛ و**Key Management** هو الأهم.
- **أنواع التشفير**:
  - **Symmetric** (مفتاح واحد للتشفير وفك التشفير): AES، 3DES.
  - **Asymmetric** (مفتاحين مرتبطين: Public و Private): RSA، ECC.
  - الـ Asymmetric بيتستخدم في **Key Exchange** وفي **Digital Signature** (التوقيع الرقمي).
- **Digital Signature**: المرسل بيعمل Hash للرسالة ويوقعها بالـ **Private Key**؛ المستقبل بيفك التوقيع بالـ **Public Key** ويقارن الـ Hash. ده بيثبت الـ Authenticity و Non-repudiation.
- المحاضر قال: **الـ Key هو الحاجة الأهم** — الـ Algorithm معروف والـ Strength معروف، المشكلة في حماية الـ Key.
- ✅ **Key Lifecycle** (6 مراحل):
  1. **Generation** (إنشاء): لازم تكون Random وقوية، ومعمولة في Secure environment (HSM).
  2. **Distribution** (توزيع): بيتوزع بطريقة آمنة (مش بالإيميل).
  3. **Loading / Storage** (تحميل وتخزين): بيتخزن في Secure device.
  4. **Retirement / Rotation** (تغيير): لما الـ Key يتغير أو الـ Cryptoperiod يخلص.
  5. **Destruction** (إتلاف): الـ Key يتحذف بشكل آمن.
  6. **Compromise** (لو اتكشف): يتغير فوراً.
- ✅ **Key Distribution**: الـ Key مش بيتبعت كامل؛ بيتقسم لـ **Components** (Key Components) وبيتبعت بطرق مختلفة:
  - **Tamper-evident Bag (شنطة مغلقة)**: كل Component في Envelope مغلقة، وبتتبعت مع **Courier** مختلف.
  - **Serialized Bag (شنطة متسلسلة)**: بتتحمل بـ Serial Number.
  - **Tamper-resistant Container**: حاوية مقاومة للتلاعب.
- المحاضر قال: الـ Key Components **مش بتتبعت بالإيميل**؛ ولو اتبعتت كلها مع Courier واحد يبقى فيه Risk.
- **Check Value (KCV)**: بتتحسب لكل Component، وبتتحقق عند الاستلام عشان تتأكد إن الـ Component صح.
- ✅ **Key Ceremony (حفل إنشاء المفاتيح)**: لما يتعمل الـ Key داخل الـ HSM، بيتعمل بحضور **أكتر من شخص** (Dual Control)؛ كل شخص بيدخل Component.
- المحاضر قال: الـ Custodians (الأشخاص اللي بيحملوا الـ Components) لازم يكونوا **منفصلين**، ومش ممكن نفس الشخص يملك اتنين Components.

### 3.6.1 — أنواع الـ Storage للـ Key
- ✅ **Key Encryption Key (KEK)** بيشفر الـ Data Encryption Keys (DEK). الـ KEK بيتخزن في HSM.
- المحاضر شرح: الـ DEK بيتشفر بالـ KEK قبل ما يتخزن في الـ Database.
- ⚠ المحاضر قال: "الـ Wallet = KEK"، ومحتاج تأكيد.

### 3.6.2 — Disk-level و Storage-level و Application-level (تشفير)
- ✅ Disk-level Encryption (زي BitLocker) — ⚠ المحاضر قال إنه كان **Acceptable حتى PCI DSS v3.2.1**، وبعد كده **Not Acceptable** إلا في حالة **Removable Media** بس.
- ✅ Storage-level Encryption (زي EMC Storage مع Encryption Feature): ⚠ المحاضر قال إنه كان Acceptable قبل v4 وبعد كده **مش Acceptable**.
- ✅ **Application-level Encryption**: مسموح؛ ده أفضل نوع.
- ✅ **Database-level Encryption (TDE)**: مسموح لو متضبط على الـ Columns المطلوبة.

### 3.6.3 — Cryptography Standards (الـ Algorithms المعتمدة)
- المحاضر قال: **AES-256** للتشفير، **RSA-2048+** للـ Asymmetric، **SHA-256+** للـ Hashing.
- ⚠ مش متأكد إن الأرقام دي بالتحديد في المعيار (الـ Requirement 3.7.x و 4.2.1) — محتاج تأكيد.

### 3.6.4 — الـ Cryptoperiod (فترة صلاحية المفتاح)
- ✅ (من Requirement 3.7.4) الـ Keys لازم تتغير بعد **Cryptoperiod** محدد (المحاضر قال: مرة كل سنة أو سنتين حسب نوع الـ Key) ⚠.
- ✅ **Key Compromise**: لو الـ Key اتكشف، يتغير فوراً.
- ✅ **Key Retirement**: الـ Key القديم بيتخزن للـ Decryption بس (مش للـ Encryption الجديد) لحد ما كل الداتا تتعمل لها Re-encrypt.

## 3.7 — مكونات الـ Key و Dual Control  [من التسجيلات]
- ✅ **Split Knowledge**: كل شخص يعرف جزء بس.
- ✅ **Dual Control**: مفيش شخص واحد يقدر يوصل للـ Key لوحده.
- المحاضر قال: "الـ Dual Control لازم يتراجع كل 3 شهور".
- ⚠ المحاضر قال كمان: "الـ Key Components تتتراجع كل قد ايه؟"؛ الإجابة في تسجيل تاني.

## 3.8 — Golden Rule و PVV (Card Verification / PIN Verification)  [PCI_Recording_Req3_GoldenRule_PVV]
- ✅ **Golden Rule**: **ما تعملش Store لأي Sensitive Authentication Data (SAD)** بعد الـ Authorization (CVV/CVC، Track Data، PIN Block).
- المحاضر قال: الـ **Service Code** موجود في Track 2 (ومعناه إن الكارت Chip أو Magnetic، وبيتكتب بـ 3 أرقام).
- الـ **PIN Block**: مش بيتخزن بعد اكتمال الـ Authorization، زي الـ Track.
- ✅ **3.3.1 / 3.3.2** ⚠ (بالترقيم اللي ذكره المحاضر): "This requirement is not eligible for any customized approach" → يعني **مفيش Customized Approach** للـ SAD، ومفيش Compensating Control عشان ماتعملش Store.
- السؤال: هل ممكن Workaround للـ SAD؟ المحاضر قال: **لا**. الإجابة الصح لأي سؤال من ده "لا".
- **الاستثناء**: لو الـ Issuer (البنك المصدر) محتاج يحفظ الـ PIN Block/PVV، ممكن ومع Strong Cryptography؛ الـ Acquirer ممنوع يحفظه.

### 3.8.1 — PVV (PIN Verification Value)
- المحاضر شرح: الـ **PVV** = قيمة بتتحسب من الـ PIN والـ PAN (بـ Key) عشان البنك يتحقق من الـ PIN من غير ما يحتفظ بالـ PIN نفسه.
- الـ PVV ممكن يتخزن (لأنه مش PIN) لكن لازم يتشفر بـ Strong Cryptography.
- ✅ الـ PIN Block: بيتعمل له **Encryption** في الـ HSM، وبيتراجع بالـ PVV.
- **التدفق**: الكارت → الـ ATM/POS يشفر الـ PIN Block → الـ Acquirer → الـ Network → الـ Issuer's Switch → الـ HSM بتاع الـ Issuer → الـ PVV بيتقارن → النتيجة بترجع.
- المحاضر قال: **الـ PIN Block بيتعمل له Encryption جديد عند كل ترانزاكشن**؛ والـ PVV بيتحسب ويتقارن كل مرة.

### 3.8.2 — Service Provider (Processor)
- المحاضر ذكر إن في **Service Providers** (زي Modern/Mod Pay ⚠ و Meeza ⚠ و Visa/MasterCard) بيقدموا خدمات للبنوك زي الـ Card Management System أو الـ Switch أو الـ Payment Gateway.
- ✅ الـ Service Provider بيعمل Compliance (AOC) ومسؤول عن الـ Logical Controls؛ الـ Physical بيتورث من الـ Cloud Provider لو هو Cloud.
- ⚠ اسم الـ Processor اتكتب بالعربي في التفريغ ومحتاج تأكيد.

### 3.9 — Remote Access و Copy (لو الـ Admin عايز ينسخ PAN)  [من Masking_Encryption، مراجعة]
- ✅ الـ Remote Access اللي بيوصل للـ PAN لازم يتعمل له Control يمنع النسخ.
- الـ Exception لازم يكون موثق ومبرر.

## 3.10 — Keyed Hashing و Key Inventory  [PCI_Recording_Req3_KeyMgmt_BitLocker]
- ✅ **3.5.1.1**: الـ Hash اللي بيتعمله Render للـ PAN unreadable لازم يكون **Keyed Cryptographic Hash** (HMAC أو ما يشابهه) على **الـ PAN كامل**، مع Key Management حسب 3.6 و3.7. (يعني Hash عادي من غير Key مش كفاية).
- المحاضر شرح الـ Hash: ممكن يتعمل على الـ **Mobile Banking** (الـ Hash بيتعمل وبيتخزن وبيتقارن، ومش بيرجع للـ PAN الكامل).
- **Key Inventory (جرد المفاتيح)**: لازم تبقى عندك Matrix/Sheet بكل الـ Keys (زي Asset Inventory): اسم الـ Key، نوعه، مكانه، الـ Custodians، تاريخ الإنشاء، وتاريخ الانتهاء.
- ✅ **Key Check Value (KCV)** بيتعمل لكل Key للتأكد إنه صح عند التخزين والتحميل؛ الـ KCV مش بيكشف الـ Key نفسه.

## 3.11 — Encryption Levels (مستويات التشفير)  [PCI_Recording_Req3_KeyMgmt_BitLocker]
- **Disk-level Encryption** (زي BitLocker): بيشفر الـ Drive كله (أو Partition). المحاضر قال: لو الـ Drive مفتوح والـ User عامل Login عادي، الداتا بتبقى Decrypted → **مش كفاية لـ PAN**.
- ✅ **3.5.1.1 (وفي المعيار)**: Disk-level encryption **لوحده** مش كافي لحماية الـ PAN؛ لازم Column/File/Field-level أو Application-level على الـ Data نفسها. (المحاضر: "فايل ليفل أو كولوم" — مستويات أعلى).
- **Column-level Encryption**: التشفير على عمود معين في الـ Database (زي عمود الـ PAN).
- **File-level Encryption**: تشفير على مستوى الملف.
- **Application-level Encryption**: الـ Application بتشفر الداتا قبل ما توصل للـ Database.
- المحاضر قال: الـ Disk-level ممكن يبقى كـ **Extra Layer**، بس مش بديل.
- ⚠ المحاضر قال إن التشفير على الـ USB (Removable Media) مسموح بالـ Disk-level.

## 3.12 — Key Sharing (Service Provider)  [PCI_Recording_Req3_KeySharing]
- المحاضر شرح إن **Service Provider** (زي Processor أو Payment Gateway) بيوزع الـ Keys للبنوك والـ Merchants.
- المحاضر قال: لو الـ Service Provider بيجنريت Key واحد لكل البنوك، ده **مش مقبول** (Key Sharing = مخاطرة).
- الـ Keys لازم تتوزع بطريقة **Secure**: بتتشفر بـ Public Key للـ Recipient أو بـ Key Exchange، مش بتتبعت بالـ Plaintext.
- ✅ **3.6.1.1 / 3.7.9** (Service Providers): لازم يشاركوا الـ Keys مع العملاء بطريقة آمنة وموثقة.

## 3.13 — Crypto Period (فترة استخدام المفتاح)  [PCI_Recording_Req3_CryptoPeriod]
- ✅ كل Key ليه **Cryptoperiod** (فترة صلاحية) محددة؛ بعدها لازم يتغير.
- المحاضر شرح بمثال: الـ **DUKPT** (Derived Unique Key Per Transaction): الـ Key بيتحدد بالـ **Transaction Counter**؛ كل Transaction ليها Key جديد، والـ Base Key (BDK) بيتغير لما الـ Counter يوصل للحد الأقصى.
- مثال المحاضر: الـ Base Key عنده 8 مليون Transactions، وفي حاجة بتوصل لتريليون. لما الـ Counter يوصل للحد، الـ Key لازم يتغير.
- ✅ الـ **Key Rotation** لازم يبقى له Mechanism واضح (مش يدوي عشوائي).
- ⚠ الأرقام (8 مليون / تريليون) مثال من المحاضر، مش رقم رسمي من المعيار.

## 3.14 — Key Management Summary (ملخص)
1. Keys لازم تتخزن في **HSM** (أو Key Vault مع Dual Control).
2. Keys لازم يبقالها **Inventory**.
3. Keys لازم تتغير حسب **Cryptoperiod**، ولو اتكشفت تتغير فوراً.
4. Keys لازم تتوزع بطريقة **Secure** (Key Components، Tamper-evident Bags، Courier مختلف، KCV).
5. Keys لازم يكون ليها **Custodians** (أشخاص محددين) مع **Split Knowledge** و**Dual Control**.

## 3.15 — Key Components و الـ HSM و Removable Media (تكملة من PCI_Recording_Req3_KeyComponents_HSM)
- ✅ **3.5.1 (Unreadable) على الـ Removable Media**: لو الـ PAN على USB أو Hard Disk خارجي، لازم يتشفر بـ Strong Crypto، والـ Decryption Key **ممنوع يكون مربوط بنفس اليوزر** اللي بيفتح الـ Media (Authentication مختلف عن الـ Default).
- ✅ **Logical Access للـ Removable Media**: لو الـ Media مشفر على Level الـ File/Partition، لازم يتعمل **Logical access control** عشان الـ OS نفسه ما يقدرش يوصله بدون المفتاح.
- ✅ **Key Storage** (3.6.1.x): المفاتيح تتخزن في **أقل عدد من الـ Custodians** (Fewest number of custodians necessary)، وفي **أماكن أو أشكال محدودة** (Few possible locations and forms).
- ✅ **Key Hierarchy Rule**: الـ **KEK (Key Encryption Key) لازم يكون أقوى أو مساوي** للـ **DEK** (Data Encryption Key) — ممنوع الـ DEK يكون أقوى من الـ KEK.
- ✅ **Key Check Value** بيتخزن بدل الـ Key كلير (زي Key Inventory في R03 — Check Value مش بيكشف المفتاح).
- ✅ **Key Management Policy** لازم تحدد: إزاي الـ Key يتولد، إزاي يتخزن، إزاي يتغير، إزاي يتدمر، ومين مسؤول عن كل مرحلة.
- ✅ **Data Discovery (Card Data Scan)**: بيتعمل على كل **Schema / Table / Column** في الـ Database؛ لو لقى PAN كلير في عمود → لازم يتعمل له Encryption أو Masking أو Tokenization، أو يتمسح.
- المحاضر قال: "افتح الـ Table، لو لقيت رقم كارت كلير → Finding"، و"فحص الـ Wallet/Config: لو الـ Key مخزن كلير جنب الداتا المشفرة → Finding".
