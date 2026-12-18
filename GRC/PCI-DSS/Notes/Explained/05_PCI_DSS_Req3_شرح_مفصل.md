# PCI DSS — Requirement 3: حماية بيانات الكارت المخزنة (Protect Stored Account Data) — شرح مفصل

> **المصادر:** `PCI_Recording_Req3_Intro`، `PCI_Recording_Req3_SAD`، `PCI_Recording_Req3_Masking_Encryption`، `PCI_Recording_Req3_Cryptography_Keys_Lifecycle_Courier_Encryption`، `PCI_Recording_Req3_GoldenRule_PVV`، `PCI_Recording_Req3_KeyMgmt_BitLocker`، `PCI_Recording_Req3_KeySharing`، `PCI_Recording_Req3_CryptoPeriod`، `PCI_Recording_Req3_KeyComponents_HSM`.
> **الأسلوب:** "المحاضر قال" = كلام المحاضر مرتب. "معناه بالظبط" = شرح المصطلح. ⚠ = محتاج تأكيد أو التفريغ فيه غلط أو المحاضر تكلم فيه بشكل متعارض. ✅ = متأكد من نص PCI DSS v4.0.1.

---

## 3.1 — المقدمة: الـ Requirement 3 بيتكلم عن إيه؟

### المحاضر قال
- الـ Requirement 3 بيتكلم عن **حماية الداتا وهي مخزنة** (Protect stored account data). الـ Requirement 4 بيتكلم عن الداتا وهي **بتتنقل** (Transmission).
- المحاضر قال: "اللي بيحفظ ما بيفهمش". يعني ماتحفظش الأرقام، افهم الـ Logic.
- المحاضر قال إن الـ Requirement فيه **أرقام** (زي كل 6 شهور أو 12 حرف للباسورد) والأرقام دي بتتحفظ، لكن الأهم إنك تفهم **ليه** الحاجة مطلوبة.
- المحاضر قال: بعد الـ 12 Requirement في **Appendices** (ملاحق) مش هنتكلم عليها دلوقتي.
- **Account Data** = الداتا اللي تخص الحساب، وأهمها **PAN** (رقم الكارت). ممكن تلاقيها في: قاعدة بيانات، Excel، PDF، Log، Transaction file، Screenshot.

### معناه بالظبط
- **Account Data**: ✅ المعيار بيقسمه لـ Cardholder Data (PAN، اسم صاحب الكارت، تاريخ الانتهاء، Service Code) و Sensitive Authentication Data (CVV، PIN Block، Track data).
- **Protect stored**: الحماية وهي في مكان التخزين (Disk، DB، Backup، Log).
- **Appendix**: ملحق في المعيار (زي Customized Approach أو Service Provider).

---

## 3.2 — Keep It to a Minimum (أقل تخزين ممكن)

### المحاضر قال
- الداتا **لازم تتخزن بس لأغراض البيزنس** ("As per business need").
- مثال المحاضر: الـ PAN ممكن يبقى مع **Settlement** أو **Customer Service** أو **Risk**، لكن **ما ينفعش** يبقى مع **Marketing** أو **HR** لو مش محتاجينه.
- المحاضر قال: الـ Marketing ممكن يكون عنده Storage أقوى من الـ Settlement، ومع ذلك **مش مسموح** له بالداتا. (يعني الأمان مش بيتقاس بقوة السيرفر، بيتقاس بالحاجة).
- المحاضر قال: "الـ Data Retention Policy" و"Data Disposal Policy" هم اللي بيحكموا الموضوع ده.

### معناه بالظبط
- ✅ **3.2.1**: "Account data storage is kept to a minimum through implementation of data retention and disposal policies، procedures، and processes."
- **Data Retention Policy**: بتحدد **إيه** الداتا اللي تتحفظ و**لحد إمتى**.
- **Data Disposal Policy**: بتحدد **إزاي** الداتا تتمسح لما تخلص مدتها.
- **Need-to-know / Business need**: الحاجة بتتحفظ لو فيه سبب تشغيلي حقيقي.

---

## 3.3 — Retention و Disposal (الاحتفاظ والإتلاف)

### المحاضر قال
- **Retention period** (مدة الاحتفاظ): **مفيش رقم ثابت في الـ PCI**. كل Entity تحدد المدة بتاعتها (3 سنين، 5 سنين، 15 سنة، 20 سنة). المحاضر قال: "حطها 15 سنة، حطها 20 سنة، بس ما تحطهاش بيرمننت" (يعني مفيش حاجة تتحفظ للأبد).
- المحاضر قال: الـ Retention يتحدد حسب **الـ Business** والـ **Legal requirements** (زي كام سنة القانون بيطلب تتحفظ فيها الفواتير).
- المحاضر قال: **ممكن تتجدد** المدة لو محتاج الداتا أكتر، لكن لازم يتوثق ويتبرر.
- **Disposal** (الإتلاف): لما المدة تخلص، لازم الداتا تتمسح، وده ممكن يتم بطريقتين: **Logical** (داتا رقمية) أو **Physical** (ورق أو كارت).

### معناه بالظبط
- **Retention**: حفظ الداتا لمدة محددة.
- **Disposal**: إتلاف الداتا بعد المدة.
- **Logical Disposal (داتا رقمية)**:
  - **Normal Delete** (المسح العادي): الملف يتشال من الـ Index بس الداتا لسه موجودة، وممكن تتسترجع بأدوات (Recovery tools). المحاضر قال: "الـ Shift + Delete"، و"في سكريبتات بترجعه عادي".
  - **Secure Delete** (المسح الآمن / Wipe): الداتا بتتكتب فوقها بيانات عشوائية (Overwrite)، فمفيش حاجة ترجع. المحاضر قال: "ده اسمه Permanent Delete، ممكن محتاج Physical Wipe للـ Disk".
- **Physical Disposal (ورق أو كارت)**:
  - **Cross-cut shredding (تقطيع متقاطع)**: المحاضر قال في Intro إن الـ Shredder العادي (تقطيع طولي) **مش مقبول** لأن الشرايط ممكن تتجمع تاني، والـ Cross-cut أفضل. ⚠ التسجيل بتاع Media_Backup قال إن الـ Cross-cut **مقبول** ومفيش تناقض واضح، لكن الأكيد: الـ Strip cut لأ.
  - **Incineration (الحرق)**: الورق يتحرق.
  - **Pulping / Powdering (تفتيت لمسحوق)**: الورق يتحول لبودرة.
- ⚠ المحاضر قال إن في شركات بتعمل Carbon footprint (بصمة كربونية) وده مش مرتبط بالـ PCI.

---

## 3.4 — الـ Sensitive Authentication Data (SAD): ممنوع يتخزن بعد الـ Authorization

### المحاضر قال
- **SAD** = بيانات التحقق الحساسة: **CVV**، **PIN** و**PIN Block**، و**Track data** (Track 1 و Track 2).
- **Golden Rule** (القاعدة الذهبية): **ما تعملش Store لأي SAD بعد الـ Authorization**، حتى لو متشفرة.
- المحاضر شرح **الـ Authorization**: الترانزاكشن بتبدأ من الـ POS أو الـ Online → Acquirer → Scheme → Issuer. الـ Authorization بيتم **في الرجعة** (Response): لما الـ Response يرجع بـ Approved، الـ Authorization خلص.
- المحاضر قال: الترانزاكشن بياخد **5 لـ 10 ثواني**. والـ SAD ممكن يتخزن **بس** أثناء الثواني دي (يعني في الميموري، مش في الداتابيز).
- المحاضر قال: "حتى لو الـ PIN Block مشفر، لو اتخزن بعد الـ Authorization = مخالفة".
- المحاضر ذكر **Track 2**: بيحتوي على PAN + تاريخ الانتهاء + Service Code + بيانات تانية. وفيه شرح إن الـ Track 2 بيتعمله Log غالباً في الأنظمة، وده Finding.

### معناه بالظبط
- ✅ **3.3.1**: "SAD is not stored after authorization، even if encrypted."
- ✅ **3.3.1.a / 3.3.1.b**: الـ Assessor بيتأكد إن مفيش SAD في الداتابيز أو الـ Logs أو الـ Backups بعد الـ Authorization.
- **Authorization**: الموافقة على الترانزاكشن (البنك بيتحقق من الرصيد والـ PIN والـ CVV). ⚠ الـ Authorization بيحصل في الرجعة (Response) حسب المحاضر.
- **Service Code**: 3 أرقام في Track 2 بتوضح نوع الكارت (Chip، Magnetic، Online restrictions).
- **Track 1 / Track 2**: الشريط المغناطيسي للكارت. ⚠ المحاضر ما فصلش المحتوى كاملاً.

> **ملحوظة مهمة:** ✅ المحاضر قال إن ده **مفيش فيه Customized Approach** ومفيش Compensating control. يعني الحل الوحيد هو **ما تخزنهوش**.

---

## 3.5 — الـ Issuer Exception (استثناء الـ Issuer)

### المحاضر قال
- الـ **Issuer** (البنك المصدر للكارت) مسموح له يخزن SAD في حالات محدودة، بـ **Business justification** موثق، وتحت **Strong encryption** وAccess control.
- المحاضر قال: "الـ Acquirer ممنوع يخزن حاجة، والـ Issuer مسموح في حالات محدودة".
- ⚠ المحاضر ما اتكلمش على التفاصيل الكاملة للاستثناء.

### معناه بالظبط
- ✅ **3.3.3**: الـ Issuer ليه استثناء يخزن SAD، بس بشرط إنه يكون في Business justification وتشفير قوي.

---

## 3.6 — PAN Masking (إخفاء أرقام الكارت عند العرض)

### المحاضر قال
- الـ PAN بيتعمله **Masking** لما يتعرض على الشاشة: **أول 6 أرقام (BIN) وآخر 4 أرقام** بس، والباقي بيتخفي (XXXX).
- المحاضر شرح ليه: أول 6 أرقام بيتكرروا كتير (لأنها بتحدد البنك)، آخر 4 بيكونوا فريدين (ممكن يتكرروا بس أقل)، والوسط هو اللي يميز الكارت.
- المحاضر قال: **الـ Full PAN** محتاجينه بعض الناس زي الـ **Settlement** والـ **Chargeback** والـ **Fraud** للعمليات الحساسة. ده لازم يكون **Authorized access** موثق.
- المحاضر قال: الـ Business need بيحدد مين يشوف Full PAN.

### معناه بالظبط
- ✅ **3.4.1**: "PAN is masked when displayed (the BIN and last four digits are the maximum number of digits to be displayed)."
- **Masking**: إخفاء جزء من الرقم بـ X أو *.
- **BIN**: أول 6 أرقام (أو 8 حسب البنك).
- ⚠ المحاضر قال "BIN 6 أو 8 حسب البنك". المعيار بيقول الحد الأقصى BIN + آخر 4، فـ 8 مش حد ثابت.

---

## 3.7 — Remote Access و نسخ الـ PAN (Copy/Paste)

### المحاضر قال
- الموظف ممكن يعمل **Remote access** (زي RDP أو SSH) من البيت لسيرفر فيه الـ PAN.
- لو الموظف عمل **Copy** للـ PAN وحفظه على لابتوب البيت، ده **Risk كبير**.
- المحاضر قال: لازم يتعمل **Technical control** يمنع الـ Copy/Paste أو الـ Relocation للـ PAN.
- المحاضر ذكر **DLP (Data Loss Prevention)**: برنامج بيتركب على السيرفر وبيمنع نسخ الداتا، وممكن يتحط على الـ **Email gateway** وبيمنع الإيميل اللي فيه رقم كارت من الخروج (Quarantine).
- المحاضر قال: لو فيه **Business need** إن الـ PAN يتبعت (زي Visa/MC Submission)، لازم يكون فيه **Exception** موثق ومعتمد.
- المحاضر قال: الـ **Security team** بيفتح **Incident** لو حد حاول يعمل الكلام ده.

### معناه بالظبط
- **Remote access**: الدخول على سيرفر من مكان بعيد.
- **Copy/Paste control**: منع النسخ من الشاشة للجهاز الشخصي.
- **DLP**: برنامج بيكتشف الداتا الحساسة (PAN) في الترانسفير ويوقفها.
- **Quarantine**: الـ Email يتحجز ومايتبعتش لحد ما يتراجع.
- ✅ ده متعلق بـ 3.5.1 (Unreadable) و Requirement 1.5 (Dual-homed devices).

---

## 3.8 — Render Unreadable (تحويل الـ PAN لشكل مش مقروء) ✅ 3.5.1

### المحاضر قال
- الـ PAN لازم يتحوّل لـ **Unreadable** (مش مقروء) في **أي مكان** بيتخزن فيه، بواحدة من الطرق دي:
  1. **One-way Hash** (هاش في اتجاه واحد): بيتعمل Hash للـ PAN والـ Hash مش ممكن يتعكس.
  2. **Truncation** (القص): بيتشال جزء من الرقم، زي الـ Masking بس في الداتابيز نفسها (الـ PAN الكامل مش موجود أصلاً).
  3. **Index Tokens** (توكن بفهرس): بيتبدل الـ PAN بقيمة عشوائية (Token)، والـ mapping بين الاتنين متخزن في مكان آمن تاني.
  4. **Strong cryptography** (تشفير قوي): الـ PAN بيتشفر بـ Key، وممكن يتفك بالـ Key.
- المحاضر قال: "Unreadable" معناها إن الداتا لما تفتح الملف تلاقي كلام غريب (مكعبات ونجوم ودوائر).
- المحاضر شرح **TDE (Transparent Data Encryption)**: الداتابيز بتشفر نفسها بـ Key، والـ Key بيتخزن في **Wallet** (محفظة) متحمية بـ Password. الـ Key بيتحمل وقت التشغيل، فالتطبيق يشوف الداتا كلير.
- المحاضر قال: "الـ Application-level encryption": التطبيق نفسه بيشفر الداتا في الميموري قبل ما تتكتب في الداتابيز، وبيفكها لما يحتاجها. ده أفضل نوع بس **بيأثر على الـ Performance**.
- المحاضر قال: **الـ Column-level** و**Tablespace-level** و**Database-level** كلهم أنواع TDE.

### معناه بالظبط
- ✅ **3.5.1**: "PAN is rendered unreadable anywhere it is stored by using any of the following approaches: one-way hashes based on strong cryptography، truncation، index tokens، strong cryptography with associated key management processes and procedures."
- **Hash**: دالة رياضية مش ممكن تتعكس. ✅ 3.5.1.1 بيقول إن الـ Hash لازم يكون **Keyed** (بمفتاح) على الـ PAN كامل.
- **Tokenization**: استبدال PAN بـ Token؛ الـ Token مش له معنى إلا لو عرفت الـ mapping.
- **TDE**: تشفير الداتابيز على مستوى الملف (Tablespace)، Transparent لأن التطبيق مش شايفه.
- **Wallet**: مكان متحمي بيتخزن فيه المفاتيح (زي Oracle Wallet).
- **Performance**: التشفير والفك بياخد وقت CPU، فممكن يبطئ السيستم.

---

## 3.9 — Keyed Hash و Disk-level Encryption (BitLocker)

### المحاضر قال
- **Keyed Hash**: الـ Hash لازم يتعمل بـ Key (HMAC مثلاً). ✅ 3.5.1.1: "Hashes used to render PAN unreadable are keyed cryptographic hashes of the entire PAN، with associated key-management processes and procedures."
- المحاضر قال إن الـ Hash العادي (بدون Key) **مش كافي** لأن الهاكر ممكن يعمل **Brute force** (تجربة كل الأرقام الممكنة) على الـ Hash.
- **Disk-level encryption (زي BitLocker)**: المحاضر قال:
  - كان **مقبول** في إصدار 3.2.1 من المعيار.
  - **من إصدار 4**: مش مقبول كحل وحيد للـ PAN على الـ Disk الثابت (Non-removable)، إلا لو على **Removable media** (USB، Hard disk خارجي).
  - المحاضر قال: "لو الـ Drive مفتوح والـ user عامل login، كل الداتا بتبقى Decrypted".
- ✅ **3.5.1.1 (Keyed Hash)** و**3.5.1.2** (التشفير على مستوى الـ Disk) — ⚠ الرقم 3.5.1.2 مش متراجع في التسجيل.

### معناه بالظبط
- **Brute force**: تجربة كل الاحتمالات.
- **Keyed Hash (HMAC)**: Hash مع Key، لو مش عارف الـ Key مش ممكن تحسبه.
- **Disk-level encryption**: تشفير القرص كله. ✅ لازم يكون مع Access control منفصل على الداتا.
- **Removable media**: وسيط ينقل (USB, External HDD).

---

## 3.10 — Key Management (إدارة المفاتيح)

### المحاضر قال
- **الـ Key هو الحاجة الأهم** في التشفير. الـ Algorithm معروف والـ strength معروف، والمشكلة كلها في حماية الـ Key.
- المحاضر قال: "لو الـ Key اتكشف، التشفير كله بيبقى ملوش لازمة".
- **Symmetric encryption** (تشفير متماثل): مفتاح واحد للتشفير وفك التشفير (AES، 3DES).
- **Asymmetric encryption** (تشفير غير متماثل): مفتاحين: Public (للتشفير) و Private (لفك التشفير). بيستخدم في **Key exchange** و**Digital signature**.
- **Digital signature (التوقيع الرقمي)**: المرسل بيعمل Hash للرسالة، ويوقعها بالـ Private key. المستقبل يفك التوقيع بالـ Public key ويقارن الـ Hash. ده بيثبت إن الرسالة جاية منه.
- المحاضر قال: "HSM بيستخدم asymmetric في الـ digital signature".

### Key Lifecycle (دورة حياة المفتاح)
- المحاضر قال: الـ Key ليه **6 مراحل** لازم كل واحدة تتأمن:
  1. **Generation** (الإنشاء): لازم يكون Random وقوي، ويتعمل في بيئة آمنة (HSM).
  2. **Distribution** (التوزيع): لازم يتوزع بطريقة آمنة، مش بالإيميل.
  3. **Storage** (التخزين): في جهاز آمن زي HSM.
  4. **Use** (الاستخدام): بيتستخدم في الغرض المحدد بس.
  5. **Rotation / Retirement** (التغيير): لما المفتاح يخلص مدته أو يتعدى المدة.
  6. **Destruction** (الإتلاف): يتمسح بشكل آمن.
- المحاضر قال: "لو الكي اتكشف، لازم يتغير فوراً".

### Key Distribution (توزيع المفتاح) والـ Key Components
- المحاضر قال: **المفتاح مش بيتبعت كامل**. بيتقسم لـ **Components** (أجزاء)، وكل جزء بيتبعت بطريقة مختلفة.
- **طرق التوزيع اللي المحاضر ذكرها**:
  - **Tamper-evident bag** (شنطة مغلقة بتكشف لو اتفتحت).
  - **Serialized bag** (شنطة عليها رقم تسلسلي).
  - **Tamper-resistant container** (حاوية مقاومة للتلاعب).
- المحاضر قال: "كل Component بيتبعت مع **Courier** مختلف" (عشان ما يتجمعوش عند شخص واحد).
- **KCV (Key Check Value)**: قيمة تتحسب لكل Component، والمستلم بيتأكد منها عند الاستلام. ⚠ المحاضر قال إن الـ KCV ما يكشفش المفتاح.

### Key Ceremony (حفل إنشاء المفتاح)
- المحاضر قال: المفتاح الأساسي (Master Key) بيتعمل في **حفل** بحضور أكتر من شخص.
- المحاضر قال: الـ **Custodians** (الحاملين للـ Components) لازم يكونوا **من أقسام مختلفة** (Finance، Legal، HR، Security)، ومايرفعوش تقاريرهم لنفس المدير.
- المحاضر شرح: كل شخص بيدخل جزئه على الـ HSM عن طريق **Smart card**.
- المحاضر قال: "الـ Components بتتحول بـ XOR (عملية رياضية) عشان تطلع المفتاح الكامل".

---

## 3.11 — Dual Control و Split Knowledge (التحكم الثنائي ومعرفة مقسمة)

### المحاضر قال
- **Split Knowledge**: كل واحد يعرف جزء بس من المفتاح.
- **Dual Control**: لازم اتنين (أو أكتر) يكونوا موجودين عشان يوصلوا للمفتاح. المحاضر مثال: "أنا ما أقدرش أوصل للـ key لوحدي، وانت ما تقدرش توصل لوحدك".
- المحاضر قال: "الـ Dual control لازم يتراجع كل 3 شهور".
- المحاضر قال: "الفولت (Vault) فيه كاميرا ومفتاحين".

### معناه بالظبط
- **Split knowledge**: مفيش شخص واحد يقدر يعيد بناء المفتاح.
- **Dual control**: عملية حساسة بتحتاج شخصين على الأقل.
- ✅ **3.6.1.1**: ⚠ الرقم ده للـ Service providers (تفاصيل في المعيار).

---

## 3.12 — Key Sharing (مشاركة المفاتيح مع العملاء)

### المحاضر قال
- الـ **Service Provider** (زي Processor أو Payment Gateway) بيوزع المفاتيح للبنوك والتجار.
- المحاضر قال: لو الـ Service Provider بيعمل **Key واحد لكل البنوك**، ده **مش منطقي** وخطر.
- المحاضر قال: المفتاح لازم يتوزع **بطريقة آمنة** (مش clear text): بيتشفر بـ Public key للـ Recipient، أو بـ Key exchange.
- المحاضر قال: "لو هتشير مفاتيح مع Customers، لازم تكون بطريقة آمنة، لأن الـ PAN نفسه ممكن يكون مرتبط بالمفتاح".

### معناه بالظبط
- **Key sharing**: توزيع المفتاح على أكتر من طرف.
- **Key exchange**: طريقة تتفق فيها طرفين على مفتاح مشترك من غير ما يتبعت.
- ✅ **3.6.1.1 / 3.7.9** (Service providers): الـ SP لازم يشارك المفاتيح مع العملاء بطريقة آمنة ومتوثقة. ⚠ الأرقام دي للـ SP.

---

## 3.13 — Crypto Period (فترة استخدام المفتاح)

### المحاضر قال
- كل Key له **Cryptoperiod** (فترة صلاحية). بعدها لازم يتغير.
- المحاضر شرح بمثال **DUKPT** (Derived Unique Key Per Transaction): كل Transaction ليها Key مختلف، مشتق من Base key بـ Counter. الـ Counter بيزيد مع كل ترانزاكشن.
- المحاضر قال: "الـ Base key عنده 8 مليون Transaction، وفي حاجة بتوصل لتريليون". لما الـ Counter يوصل للحد، الـ Key لازم يتغير.
- المحاضر قال: "لازم يكون فيه Key change mechanism واضح، مش يدوي عشوائي".

### معناه بالظبط
- **Cryptoperiod**: المدة اللي المفتاح بيشتغل فيها.
- **DUKPT**: طريقة بيتشتق فيها مفتاح جديد لكل ترانزاكشن من Base key، عشان لو مفتاح ترانزاكشن واحدة اتكشف، الباقي ما يتأثرش. ⚠ أرقام المحاضر (8 مليون، تريليون) مثال، مش رقم ثابت في المعيار.
- ✅ الـ Key rotation لازم يبقى له Process موثق.

---

## 3.14 — الـ Key Storage (تخزين المفاتيح)

### المحاضر قال
- الـ Key لازم يتخزن في **أقل عدد من الأماكن والأشكال** (Few possible locations and forms).
- الـ Key ممنوع يكون **أكبر** من الـ KEK (المفتاح اللي بيشفره). المحاضر قال: "الـ Data encryption key ما ينفعش يكون أقوى من الـ Key encryption key".
- المحاضر قال إن الـ **Key inventory** (جرد المفاتيح) زي Asset inventory: كل Key وله مكان ومسؤول ومدة.

### معناه بالظبط
- **KEK (Key Encryption Key)**: مفتاح بيشفر مفاتيح تانية.
- **DEK (Data Encryption Key)**: مفتاح بيشفر الداتا.
- **Key Inventory**: جدول بيسجل كل المفاتيح وأماكنها ومسؤوليها ومدة صلاحيتها.

---

## 3.15 — الـ Key Components و الـ HSM (تفاصيل المحاضرة)  [من `Req3_KeyComponents_HSM`]

### المحاضر قال
- الـ **HSM** (Hardware Security Module) هو جهاز تشفير آمن. الـ Keys بتتعمل جواه، وبتتخزن جواه، ومش بتطلع Clear text.
- المحاضر شرح: "الـ Key المشفر بيتخزن في الـ Database، والـ Key اللي بيفكه بيتخزن في HSM".
- المحاضر قال: لو الـ **Removable media** (USB، Hard disk) فيه داتا مشفرة، لازم الـ **Decryption key** يكون **مختلف عن اليوزر** اللي بيفتح الـ Media.
- المحاضر قال: **لازم يكون فيه Logical access control** على الـ Removable media عشان الـ OS نفسه ما يقدرش يوصله بدون المفتاح.
- المحاضر قال: **Access to key is restricted to fewest number of custodians necessary**: الوصول للمفتاح محدود بأقل عدد من الـ Custodians.
- المحاضر شرح **Data Discovery**: بيتعمل Scan على كل Schema ↔ Table ↔ Column، ويدور على أرقام كروت كلير. ولو لقى → Finding.

### معناه بالظبط
- **Removable media**: ✅ 3.5.1 بتقول إن ده لازم يتشفر ويكون له Key management.
- **Fewest custodians**: عدد أقل الأشخاص اللي يشوفوا المفتاح.
- **Schema / Table / Column**: مستويات تنظيم الـ Database.

---

## 3.16 — ملخص الـ Requirement 3 (المراجعة)

| الموضوع | المطلوب | المعيار (✅) |
|---|---|---|
| Minimum storage | تخزين بس للحاجة البيزنس | 3.2.1 |
| SAD بعد الـ Authorization | ممنوع يتخزن حتى لو مشفر | 3.3.1 |
| Issuer exception | مسموح بشروط | 3.3.3 |
| PAN display | BIN + آخر 4 بس | 3.4.1 |
| PAN unreadable | Hash (keyed)، Truncation، Tokens، أو Encryption | 3.5.1 / 3.5.1.1 |
| Key Management | Generation، Distribution، Storage، Rotation، Destruction | 3.6 / 3.7 |
| Dual control | اتنين على الأقل | 3.6.1 |
| Removable media | تشفير منفصل وAccess مستقل | 3.5.1 |
| Key Components | تتوزع بطريقة آمنة، KCV، Couriers مختلفة | 3.6 / 3.7 |

---

> **الخطوة الجاية:** Requirement 4 (التشفير أثناء النقل: TLS، Certificates، Algorithms).
