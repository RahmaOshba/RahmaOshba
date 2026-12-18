# PCI DSS — Requirement 4: تشفير الداتا أثناء النقل عبر الشبكات العامة (Protect Cardholder Data in Transit) — شرح مفصل

> **المصادر:** `PCI_Recording_Req4_Policy_TLS`، `PCI_Recording_Req4_Algorithms_KeyLength`، `PCI_Recording_Req4_CertLifecycle_Wireless`، `PCI_Recording_Req4to12_Overview_Crypto_AV_Patching_Access_Logs_Testing_Policy`، `PCI_Recording_StrongCrypto_CipherInventory_EndOfLife_ExecutiveAccountability_Reviews_Inventory`، `PCI_Recording_Req4End_Req5Start_AntiMalware`.
> **الأسلوب:** "المحاضر قال" = كلام المحاضر مرتب. "معناه بالظبط" = شرح المصطلح. ⚠ = محتاج تأكيد أو التفريغ فيه غلط أو المحاضر متناقض. ✅ = متأكد من نص PCI DSS v4.0.1.

---

## 4.1 — المقدمة: الـ Requirement 4 بيتكلم عن إيه؟

### المحاضر قال
- الـ Requirement 3 كان عن **الداتا وهي مخزنة**. الـ Requirement 4 عن **الداتا وهي بتتنقل**.
- المحاضر قال: الداتا بتتنقل بين **شبكات عامة (Public networks)** زي الإنترنت، وبين **شبكات داخلية (Internal)** زي الشبكة بتاعة البنك.
- المحاضر قال إن أول حاجة في أي Requirement هي **Policy & Procedures** (السياسات والإجراءات)، وتانية حاجة **Roles & Responsibilities** (الأدوار والمسؤوليات).
- المحاضر شرح إن الـ Policy لازم تغطي: الداتا بتتنقل إزاي؟ من أنهي شبكة (Public / Internal / External)؟ مين مسؤول عن كل جزء؟

### معناه بالظبط
- **Transmission (النقل)**: الداتا وهي متحركة من جهاز لجهاز.
- **Public Network (شبكة عامة)**: أي شبكة مش تحت تحكم البنك بالكامل: الإنترنت، Wi-Fi عام، VPN عبر مزود خدمة إنترنت.
- **Internal Network (شبكة داخلية)**: الشبكة اللي البنك بيتحكم فيها بالكامل.
- **Policy & Procedures**: ✅ 4.1.1 بيطلب إن السياسات تكون مكتوبة ومحدثة ومعروفة.

---

## 4.2 — Strong Cryptography و Security Protocols (4.2.1)

### المحاضر قال
- الـ PAN لازم يتحمي **أثناء النقل عبر الشبكات العامة** باستخدام **Strong cryptography** و**Security protocols**.
- المحاضر قال: "الـ Internal network مش لازم تتشفر حسب المعيار، بس الـ Policy تحدد". ⚠ المحاضر شرح ده بشكل مرتبك في التسجيل.
- المحاضر قال: "لو فيه VPN tunnel (site-to-site) عبر الإنترنت، ده Public network، لازم يتشفر".
- المحاضر قال: "Strong cryptography" معناها **كيز (مفتاح) قوي**، و**Certificate** من **Certificate Authority** موثوقة، و**TLS** للاتصال.
- المحاضر قال: "الـ Certificate لازم تبقى valid، ولو expired لازم تتغير".

### معناه بالظبط
- ✅ **4.2.1**: "Strong cryptography and security protocols are implemented to safeguard PAN during transmission over open, public networks."
- **Strong cryptography**: تشفير معتمد من الصناعة (زي AES و RSA و TLS). ✅ المعيار بيعرّفه في الـ Glossary.
- **Security protocol**: بروتوكول بيضمن التشفير والتحقق (زي TLS أو IPsec أو SSH).
- **Certificate Authority (CA)**: جهة موثوقة بتصدر الشهادات الرقمية اللي بتثبت هوية السيرفر.
- **Certificate (شهادة)**: ملف رقمي بيثبت هوية السيرفر وبيحمل المفتاح العام (Public key).

---

## 4.3 — Key Length و الـ Algorithms (طول المفتاح ونوع التشفير)

### المحاضر قال
- المحاضر شرح إن **قوة التشفير** بتعتمد على **Algorithm** و**Key length**.
- المحاضر ذكر الجدول اللي فيه طول المفتاح لكل Algorithm:
  - **AES**: 128 bit على الأقل (والأفضل 256).
  - **RSA**: 2048 bit على الأقل.
  - **ECC (Elliptic Curve)**: 224 bit على الأقل. ⚠ المحاضر قال "224" للـ ECC.
  - **3DES (TDEA)**: المحاضر قال "Not acceptable anymore" (مش مقبول بعد الآن).
  - **DES**: مش مقبول.
- المحاضر شرح **الفرق بين Password و Key**:
  - الـ Password ممكن يكون **Complex** (فيه حروف وأرقام ورموز) بس **قصير**، فيبقى **Predictable** أو Brute-forceable.
  - الـ Key بيتقاس بالـ **Bit length**، مش بالتعقيد.
- المحاضر قال: "الـ 128 bit ده كان للـ Symmetric، والـ 2048 للـ Asymmetric".

### معناه بالظبط
- **Symmetric encryption (تشفير متماثل)**: نفس المفتاح للتشفير وفك التشفير (AES).
- **Asymmetric encryption (تشفير غير متماثل)**: مفتاحين: Public للتشفير وPrivate لفك التشفير (RSA، ECC).
- **Key length (طول المفتاح)**: عدد البتات. كل بت بيضاعف عدد الاحتمالات.
- **Brute force**: تجربة كل الاحتمالات.
- **3DES / TDEA**: ✅ NIST (المعهد الأمريكي) أوقف استخدامه للتشفير من 31 ديسمبر 2023 (⚠ المعلومة من معرفة عامة، مش من التسجيل).
- **Hashing (التجزئة)**: المحاضر قال: "الـ Hash لازم يكون SHA-256 أو أعلى" (مش MD5 ولا SHA-1).

---

## 4.4 — TLS (Transport Layer Security) والـ Versions

### المحاضر قال
- **HTTPS** = HTTP + **TLS**.
- المحاضر قال إن الـ **SSL** (النسخة القديمة) **مش آمن**، والـ **TLS** هو الآمن.
- المحاضر قال: **TLS 1.0** و**TLS 1.1**: **Not acceptable**.
- المحاضر قال: **TLS 1.2** و**TLS 1.3**: مقبولين. وفي الاتجاه المستقبلي، TLS 1.2 ممكن يبقى Not acceptable، فالأحسن TLS 1.3.
- المحاضر قال: "لو عندك Windows و Database، لازم TLS 1.2 أو أعلى. على Linux، SSH v2 أو أعلى".
- المحاضر قال: "الـ Cipher Suite" (حزمة التشفير) هي اللي بتحدد الـ Algorithm المستخدم في الـ TLS.

### معناه بالظبط
- **TLS version**: إصدار البروتوكول. ✅ PCI SSC أوضح في الـ FAQ إن المعيار **مش بيحدد version معين**، لكن بيقول إن SSL و TLS الأقدم مش Strong. ⚠ "TLS 1.2 minimum" ده تفسير المحاضر ومش نص حرفي في المعيار.
- **Cipher Suite (حزمة التشفير)**: مثال **AES-GCM** للتشفير و**SHA-256** للـ Hash.
- **Downgrade attack**: المهاجم بيخلي الاتصال يرجع لنسخة قديمة وضعيفة. ده سبب إن TLS 1.0/1.1 يتقفلوا.
- **Certificate expiry**: الشهادة لازم تتجدد قبل ما تخلص.

---

## 4.5 — IPsec و الـ VPN (Site-to-site)

### المحاضر قال
- الـ **VPN Tunnel** بين موقعين (Site-to-site) بيتعمل على **Firewall** أو **Router**. لازم نراجع الـ **Configuration** بتاعته.
- المحاضر قال: "لو IPsec، لازم نشوف الـ **IKE**: IKE version 2 أحسن من version 1".
- المحاضر قال: الـ **Diffie-Hellman group** لازم تكون قوية (DH group 14 أو أعلى). ⚠ المحاضر ذكر إن Group 1 و 2 و 5 ضعيفة.
- المحاضر قال: الـ **Encryption** لازم يكون **AES** (مش 3DES)، والـ **Hash** لازم يكون **SHA-256** أو أعلى (مش SHA-1 ولا MD5).
- المحاضر قال: "التانل مش بتتقيّم بالتشفير بس، بتتقيّم بالـ Hashing والـ Key exchange كمان".

### معناه بالظبط
- **IKE (Internet Key Exchange)**: بروتوكول بيتفق على المفاتيح للـ IPsec. IKEv1 و IKEv2.
- **Diffie-Hellman (DH)**: طريقة لإنشاء مفتاح مشترك بين طرفين من غير ما يتبعت. الـ Group بيحدد طول المفتاح.
- **Phase 1 و Phase 2**: في IKE، Phase 1 بيتفق على قناة آمنة، و Phase 2 بيتفق على مفاتيح الداتا.
- **Tunnel**: قناة مشفرة بين طرفين.

---

## 4.6 — Certificates و الـ Lifecycle (دورة حياة الشهادة)

### المحاضر قال (مثال تسجيل Req4_CertLifecycle)
- شهادة اتصدرت **30/5/2026**، وهتنتهي **29/5/2027**.
- قبل ما تنتهي، لازم يتعمل **شهادة جديدة** من **CA** ويتحط على الـ Website.
- الـ **CA Server** متوصل بـ **HSM** عشان يحمي الـ Private key بتاع الـ CA.
- المحاضر قال: "لازم يكون فيه **Inventory** لكل الـ Certificates والـ CA اللي البنك بيطلعها، ولكل الـ Keys اللي بيشفّر بيها".
- المحاضر قال: "في Website فيه كذا Certificate، ولكل واحدة: expiry date و algorithm".
- **Wireless**: المحاضر قال إن الـ Wireless connections لازم تتأمن بـ **Industry best practice** للـ Strong cryptographic authentication.

### معناه بالظبط
- **Certificate Authority (CA)**: الجهة اللي بتصدر الشهادات.
- **Private key**: المفتاح السري. لو اتكشف، الشهادة بتبقى خطر.
- **Expiry date**: تاريخ انتهاء الشهادة. لو خلصت، المتصفح بيحذر، والاتصال بيبقى غير آمن.
- **Certificate Inventory**: جدول بيسجل كل الشهادات: مكانها، تاريخ انتهاءها، الـ Algorithm، والمسؤول عنها.
- ✅ **4.2.1.1** (⚠ الرقم ده مش متراجع في التسجيل): بيطلب Inventory للـ Trusted keys والـ Certificates.

---

## 4.7 — Messaging و الـ PAN (رسائل فيها رقم الكارت)

### المحاضر قال
- **ممنوع** إن رقم الكارت الكامل يتبعت في **SMS** أو **Email** عادي (Clear text).
- المحاضر شرح: لو بيتبعت، لازم يكون **Masked** (آخر 4 أرقام بس)، أو **End-to-End encryption** (زي WhatsApp).
- المحاضر قال: "الـ End-to-End" معناها إن المفتاح بيتولد على جهاز المرسل والمستقبل بس، والسيرفر نفسه ما يقدرش يقرا الرسالة.
- المحاضر قال: "الـ Key بيتولد لكل جهاز، فلو جهاز جديد اتعمل له Install كل الـ keys بتتغير".

### معناه بالظبط
- **SMS / Email**: الداتا بتمر على سيرفرات وسيطة، فلو مش مشفرة، ممكن تتقرأ.
- **End-to-End Encryption**: التشفير من طرف لطرف، والسيرفر الوسيط ما يقدرش يفك التشفير.
- **Masked**: رقم مخفي جزء منه.

---

## 4.8 — Cipher Inventory و Review كل 12 شهر  [من StrongCrypto_CipherInventory]

### المحاضر قال
- الـ **Cryptographic cipher suites and protocols in use** لازم تتراجع و**تتوثق** على الأقل **مرة كل 12 شهر**.
- الـ **Inventory** لازم يتحدث ويتضمن: **Purpose** (الغرض)، **Where used** (مكان الاستخدام)، **Key length**، **Protocol**، و**Expiry**.
- المحاضر قال: "لازم تتابع الـ Industry trends" — لما صناعة الأمان تقول إن TLS 1.0 و1.1 مش آمنين، لازم تتحدث.
- المحاضر قال: "لازم يكون فيه **Plan** موثق للرد على التغييرات المتوقعة في الـ Cryptography" (زي الـ Playbook لو فيه Vulnerability جديدة).
- المحاضر قال: "الـ Hardware والـ Software المستخدم لازم يتراجع كل 12 شهر، عشان نتأكد إنهم لسه بيدعموا التشفير الحالي".

### معناه بالظبط
- ✅ **4.2.1.1 (⚠ رقم محتاج تأكيد)**: الـ Inventory للـ Crypto.
- **Crypto agility (المرونة التشفيرية)**: القدرة على تغيير الـ Algorithm بسرعة لما يبقى ضعيف.
- **Industry trends**: التوجهات في الصناعة (مثلاً بيانات NIST أو CISA).

---

## 4.9 — End-of-Life (EOL) و Accountability (المسؤولية)

### المحاضر قال
- لو الـ **Vendor** أعلن إن منتج هيبقى **End of Life** (زي Firewall هيبقى EOL بعد سنة)، لازم يتعمل:
  1. **Remediation plan** (خطة معالجة).
  2. الخطة لازم تكون **approved by senior management** (معتمدة من الإدارة العليا).
- المحاضر قال: لو مش هيتغير، لازم **Compensating control** (زي Restrict access).
- المحاضر قال: **Accountability (المسؤولية)**: لازم يكون فيه دوكيومنت بيقول مين مسؤول عن الـ PCI DSS compliance. لو الـ CISO، يبقى اسمه في الـ Charter.
- المحاضر قال: "لازم يكون فيه **Charter** للـ PCI DSS project يوضح مين مسؤول عن كل حاجة".
- المحاضر قال: "الـ Reviews لازم تتعمل كل 3 شهور عشان نتأكد إن الناس بتعمل شغلها".
- **Reviews** (المراجعات) بتشمل: Log review، Network config، Vulnerability scan، Standard config، Incident response.

### معناه بالظبط
- **End-of-Life (EOL)**: المنتج وقف الدعم والـ Patches.
- **Remediation plan**: خطة واضحة لتغيير المنتج، معتمدة من الإدارة.
- **Senior management**: الإدارة العليا (CEO، CIO، CISO).
- **Charter**: وثيقة بتحدد الصلاحيات والمسؤوليات لفريق المشروع.

---

## 4.10 — Asset Inventory (جرد الأصول)

### المحاضر قال
- الـ **Asset inventory** لازم يتحدث ويتضمن كل System Component في الـ Scope، مع **وصف الوظيفة** (Function).
- المحاضر قال: "لما تعمل سيرفر جديد لتطبيق جديد، لازم يتضاف للـ Inventory".

### معناه بالظبط
- ✅ **2.4.1 / 12.5.2**: الـ Inventory للـ System Components ✅ متعلق بالـ Scope.
- **Asset**: أي جهاز أو برنامج ليه قيمة.

---

## 4.11 — Anti-Malware (بداية Requirement 5 من نفس التسجيل)

> ⚠ الشرح الكامل للـ Requirement 5 هيكون في ملف مستقل. المحاضر بدأ بيه في نفس التسجيل:
- المحاضر قال: "الـ Anti-virus لازم يتركب على كل الـ System components، ويتحدث، ويعمل Scan دوري".
- المحاضر قال: الـ Components اللي **مش At risk** من الـ Malware (زي أجهزة معينة) لازم يتعمل لها **Periodic evaluation** ويتوثق.
- المحاضر قال: "الـ Anti-malware لازم يكون عنده **Real-time scan**، و**Periodic scan**، و**Logs**".

---

## 4.12 — ملخص الـ Requirement 4 (المراجعة)

| الموضوع | المطلوب | المعيار (✅) |
|---|---|---|
| Policy & R&R | مكتوبة ومحدثة ومعروفة | 4.1.1 / 4.1.2 |
| Strong crypto على الشبكات العامة | مطلوب | 4.2.1 |
| Key length | AES 128+، RSA 2048+، ECC 224+ | ⚠ (من الـ Glossary) |
| 3DES / SSL / TLS 1.0-1.1 | مش مقبولين | ⚠ (تفسير المحاضر، مش نص حرفي) |
| TLS 1.2 / 1.3 | مقبولين | ⚠ |
| Hashing | SHA-256 أو أعلى | ⚠ |
| Certificate Inventory | موجود ومحدث | 4.2.1.1 (⚠) |
| PAN في الرسائل | مش Clear text | ⚠ (من تفسير المحاضر) |
| Crypto inventory review | كل 12 شهر | ⚠ (4.2.1.1) |
| EOL technology | Remediation plan معتمد من الإدارة | ⚠ |
| Reviews | كل 3 شهور | ⚠ (12.4.2) |

---

> **الخطوة الجاية:** Requirement 5 (Anti-malware) — بعدها Requirement 6 بالترتيب.
