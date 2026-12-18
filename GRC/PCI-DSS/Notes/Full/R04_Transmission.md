# R04 — Requirement 4: تشفير الداتا أثناء النقل (Transmission) عبر شبكات عامة

> ⚠ = محتاج تأكيد أو التفريغ فيه غلط محتمل. ✅ = متراجع في PCI DSS v4.0.1.
> المصادر: Req4_Policy_TLS ✅، Req4_Algorithms_KeyLength ✅، StrongCrypto_CipherInventory_EndOfLife_ExecutiveAccountability ✅ (جزء)، Req4to12_Overview ✅ (جزء)، Req4_CertLifecycle_Wireless (لسه)، Req4End_Req5Start_AntiMalware (لسه).

## 4.1 — السياسات (زي باقي الـ Requirements)
- المحاضر قال إن أول Requirement بيتكلم على **Policy & Procedures**، والتاني على **Roles & Responsibilities**.
- الـ Policy لازم تغطي: إزاي الداتا بتتنقل، من أنهي Network (Public/Internal/External)، ومين مسؤول عن كل جزء.
- ✅ **Roles**: مين مسؤول عن الـ Transmission (Business Owner) ومين Technical (IT/Security).
- **مثال**: بنك بيبعت ملفات Settlement لشركة Outsourced (Third Party) عشان تبعتها لـ Visa/MC. الـ Policy لازم تحدد إزاي الملف ينتقل.

## 4.2 — Strong Cryptography و Security Protocols (✅ 4.2.1)
- ✅ **4.2.1**: Strong cryptography و security protocols لازم تتطبق لحماية الـ PAN أثناء النقل **عبر Public Networks** (زي الإنترنت أو Wi-Fi العام).
- **الـ Public Network** (المحاضر شرح): أي شبكة مش تحت تحكم الـ Entity بالكامل (زي الإنترنت، أو VPN عبر ISP).
- **Internal Network** (زي شبكة الموظفين الداخلية) مش بالضرورة لازم يتشفر، بس الـ Policy بتحدد.
- ✅ **Certificates و Trust Store**: لو بتستخدم TLS، لازم الـ Certificate يكون من **Certificate Authority (CA)** موثوق، ومش منتهي، ومش Self-signed بدون تبرير.
- ✅ **Key Length (طول المفتاح)** — المحاضر شرح الجدول:
  - **AES**: 128 bits minimum (أفضل 256).
  - **RSA**: 2048 bits minimum.
  - **ECC (Elliptic Curve)**: 224 bits minimum (المحاضر قال: "Rebt Curve/ECC = 224").
  - **3DES (Triple DES)**: ⚠ المحاضر قال إنه **Not Acceptable** (Deprecated)؛ ومعيار PCI الحالي بيقول إن 3DES مش مسموح في الـ Encryption الجديد.
  - **DES**: مش مقبول.
- ⚠ المحاضر قال: "مكتوب في الـ Glossary مش في المعيار نفسه" — الأرقام دي من الـ Glossary/Industry، محتاجة تأكيد من الـ PDF.
- **Password Strength مختلف عن Key Strength**: المحاضر قال إن الـ Password "I@36 Shak" ممكن يكون Complex بس Short (Brute-forceable).
- ✅ **TLS Versions** (المحاضر قال كده، ومحتاج تأكيد بالـ PCI SSC FAQ):
  - TLS 1.0 و TLS 1.1: **مش مقبولين** (Deprecated).
  - TLS 1.2 و TLS 1.3: **مقبولين**.
  - SSL: مش مقبول.
- ⚠ المحاضر قال إن الـ TLS 1.2 minimum، لكن الـ PCI SSC FAQ بيقول إن الـ PCI DSS **مش بيحدد Version معين**؛ ده محتاج تأكيد (الـ Notes السابقة كانت بتقول كده).
- ✅ **Hashing**: المحاضر قال: الـ Hash Algorithm لازم يكون **SHA-256 أو أعلى** (مش MD5 أو SHA-1).
- ✅ **Cipher Suites**: لازم تتراجع وتتوثق (4.2.1.1 ⚠ — المحاضر قال كده).
- ✅ **RC4** ممنوع.

## 4.3 — IPsec و VPN (من Req4to12_Overview)
- المحاضر شرح إن الـ **VPN** (Site-to-Site) بيتعمل Configuration على الـ Firewall أو الـ Router، ولازم يتراجع الـ Configuration.
- **IPsec**: لو بيستخدم **IKE** (Phase 1 / Phase 2)، لازم الـ Encryption Algorithm يكون **AES** (مش 3DES). المحاضر قال: "3DES Not Acceptable Anymore"، والمرجع الأقل AES-128.
- ✅ **Hashing في الـ Tunnel**: لازم يكون **SHA-256 أو أعلى**.
- ⚠ المحاضر قال: "Strong Cryptography" بالمعنى الأوسع: RSA 2048، ECC 224، AES 128+، SHA-256+.

## 4.4 — Inventory و Review للـ Cipher Suites  [StrongCrypto_CipherInventory]
- ✅ **Cryptographic Cipher Suites and Protocols in Use** لازم يتوثقوا ويتراجعوا **كل 12 شهر** (المحاضر قال كده).
- ✅ **Inventory** لازم يتحدث ويتضمن: **Purpose** (الغرض)، **Where used** (فين بتتستخدم)، **Key Length**، **Protocol**، **Expiry/Crypto-period**.
- ✅ **Industry Trends (Continuous Monitoring)**: لازم تتابع الـ Industry Announcements عن الـ Crypto Weaknesses.
  - المحاضر مثال: TLS 1.0/1.1 اتقالها "Not Acceptable" من Industry، وTLS 1.2 ممكن يبقى Not Acceptable قريب.
- ✅ **Plan لمواجهة التغييرات المتوقعة**: لازم يكون فيه Plan (Playbook / Response) لو فيه ثغرة جديدة في الـ Crypto.
- ✅ **Hardware و Software in use** لازم يتراجعوا **كل 12 شهر** عشان يتأكد إنهم لسه بيدعموا الـ Crypto.
- ✅ **End-of-Life Technology**: لو الـ Vendor أعلن End-of-Life (مثلاً "الـ Firewall ده هيبقى EOL بعد سنة")، لازم يتعمل:
  - **Remediation Plan** موافق عليه من **Senior Management**.
  - أو **Compensating Control** (زي Access Restrictions أو Network Isolation).
- ✅ **Accountability** (المسؤولية): لازم يكون فيه تحديد واضح لـ Executive Management مسؤول عن الـ PCI DSS Compliance (زي CISO أو CIO).
  - المحاضر قال: لازم يكون فيه Charter (ميثاق) للـ PCI DSS Project يوضح الفرق بين IT، Infosec، Pentest، Information Management، و Compliance.
- ✅ **Reviews كل 3 شهور**: لازم تتعمل Review للتأكد إن الناس بتعمل مهامها حسب الـ Security Policy (زي Log Review، Network Config، Vulnerability Scan، Standard Configuration، Incident Response).
- ✅ **Asset Inventory** (جرد الأصول): لازم يتحدث، ويشمل كل System Components في الـ Scope ووصف الوظيفة (Function) بتاعته.
  - المحاضر قال: لما تعمل سيرفر جديد لتطبيق جديد، لازم يتضاف للـ Inventory.

## 4.5 — Documentation و Change Management (من نفس التسجيل)
- ✅ أي تغيير لازم يتوثق (Change Request)، ويتوثق فيه الـ Impact على الـ PCI DSS Scope والـ Controls.
- المحاضر قال: الـ Change Documentation لازم يتضمن: Result Review، Remediation، وكل الـ Actions اللي اتعملت.

## 4.6 — Certificates و Lifecycle  [PCI_Recording_Req4_CertLifecycle_Wireless]
- المحاضر شرح مثال: شهادة (Certificate) اتصدرت 30/5/2026 وبتنتهي 29/5 بعد سنة؛ قبل الانتهاء لازم تتجدد وتتحط على الـ Website.
- الـ CA (Certificate Authority) بيعمل الشهادة، و**متوصل بـ HSM** عشان يحمي الـ Private Key.
- ✅ لازم يكون فيه **Inventory** للشهادات (زي Key Inventory): مين الـ Issuer، إمتى اتصدرت، إمتى تنتهي، الـ Algorithm، فين اتحطت (Website / Service).
- ✅ **Lifecycle**: الشهادة لازم تتجدد قبل الانتهاء، وتتحط بشكل آمن، والقديمة تتلغي (Revoke) أو تتحذف.
- **Wireless**: الـ Wireless Connections لازم تتأمن بـ Industry Best Practice (Strong Cryptographic Authentication & Transmission)، ولازم يكون فيه Hardening Standard للـ Wireless Controller/AP (مرتبط بـ R02).
- المحاضر قال: **الـ Industry Best Practice** مش مكتوب في الـ PCI بالتفصيل؛ الـ Hardening Standard بيتحدد من الـ Vendor أو CIS أو NIST (ده بيتكرر في R02).
- ⚠ **Messaging (WhatsApp / SMS)**: المحاضر قال إن **رقم الكارت الكامل ممنوع يتبعت برسائل** (SMS أو Email) بدون تشفير End-to-End؛ ولو بيتعرض، لازم يكون Masked (آخر 4 أرقام بس).
- المحاضر قال: الـ End-to-End Encryption (زي WhatsApp) بيتعمل بـ Keys بتتولد على الجهاز، والـ PCI مش بيتعامل مع ده على أنه Transmission مسموح لـ PAN.
- ✅ **Inventory للـ Keys والشهادات**: لازم يتسجل كل Key اتولد أو اتوزع (زي Key Inventory في R03).
- ⚠ المحاضر قال إن الـ 3 مصادر للـ Hardening هما: CIS، NIST، أو Vendor Best Practice. ✅ (ده متفق مع R02.)

## 4.7 — Anti-Malware (من Req4End_Req5Start) ⚠ (لسه)
- (هيتكتب بعد قراءة التسجيل ده.)

## 4.8 — مراجعة سريعة
1. Policy وRoles للـ Transmission.
2. Strong Crypto على كل Public Network: TLS 1.2+، IPsec بـ AES، SHA-256+.
3. Key lengths: AES-128+، RSA-2048+، ECC-224+؛ 3DES و SSL و TLS 1.0/1.1 ممنوعين.
4. Cipher Inventory وCrypto Review كل 12 شهر.
5. EOL Technology: Remediation plan موافق عليه من Senior Management، أو Compensating Control.
6. Reviews كل 3 شهور.
