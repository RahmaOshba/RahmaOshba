# ملخص PCI DSS — الجزء الأول: Requirement 1 + Scoping + الخطوات المهمة من السبورات

> **الحالة:** الجزء ده اتعمل من تسجيلات Requirement 1 (ومعاها تسجيلات Segmentation / Scoping اللي بتكمّل الفكرة) + السبورات والشرايح. الأرقام الخاصة بالـ requirements اتراجعت على نص PCI DSS v4.0.1 (ملف `85f47f4f-PCI-DSS-v4_0_1.pdf`).
>
> **الرموز:**
> - ✅ = رقم/نص متأكد منه من نص الـ PDF.
> - ⚠ = كلام من التسجيل أو السبورة محتاج تأكيد، أو التفريغ فيه غلط محتمل (ASR أو خط يد).
> - 🔁 = متكرر في أكتر من تسجيل.

---

## 0. الفكرة الكبيرة (قبل الـ Requirements)

- الـ PCI DSS عبارة عن **12 Requirement**، وكل Requirement ليه أرقام فرعية (زي 1.2.7).
- المحاضر قال: الـ Requirement 1 لازم يتعمل له **Secure Network Architecture** (معمارية شبكة آمنة)، ومعناها: مفيش اتصال مباشر من الإنترنت لقاعدة البيانات.
- المعيار بيسمح بطريقتين:
  - **Defined Approach**: تعمل زي ما المعيار مكتوب بالظبط.
  - **Customized Approach**: توصل لنفس الهدف بطريقة تانية، بس لازم تعمل **Targeted Risk Analysis** وتثبت إنها مكافئة.
  - **Compensating Control**: بديل مؤقت لما تعجز تحقق الـ requirement (زي جهاز قديم ومش بيتعمل له Patch).
- ⚠ المحاضر بيقول إن الـ Requirement 1 "أول حاجة لازم تتأكد إن بوليسي وبروسيجرز البنك بتغطيه"، وده معناه إن الـ Requirement 1 نفسه بيتطلب إن كل حاجة في الشبكة تبقى مكتوبة.

---

## 1. Requirement 1 — Network Security Controls (NSCs)

### 1.1 السياسات والإجراءات (Requirement 1.1)

- ✅ **1.1.1**: كل بوليسي وبروسيجر الخاصين بالـ Requirement 1 لازم يكونوا: **Documented** (مكتوبين)، و**Kept up to date** (متحدثين)، و**In use** (مستخدمين فعلاً)، و**Known to all affected parties** (معروفين لكل الأطراف المتأثرة).
- المحاضر شرح "Known to all affected parties" بتاعت الشبكة: يعني الـ Network Administrator والـ Operations.
- ✅ **1.1.2**: الـ Roles والـ Responsibilities لازم تكون محددة ومفهومة (المحاضر قال: لو مش متحددة، الناس ممكن ماتعرفش إنها مسؤوليتهم).
- 🔁 المحاضر قال إن ده **أساس** لأي Requirement تاني: من غير بوليسي مكتوبة، مفيش مرجع للمراجعة.

### 1.2 معمارية الشبكة والـ Configuration (Requirement 1.2)

**المكونات اللي المحاضر ذكرها (من التسجيل الكامل):**
- **Router**: بيفصل بين الـ Internet والـ Internal، وبيعمل NAT (Public IP ↔ Private IP).
- **Firewall**: بيعمل الفلترة.
- **Core Switch**: بيوزع على الـ Switches، وبيعمل Layer 3 management.
- **Leaf / Access Switches**: بتوصل السيرفرات.
- **Next Generation Firewall / Web Application Firewall (WAF)**: للـ Web Applications.

**التصميم اللي المحاضر شرحه:**
- Public IP للـ Application، Private IP جوه الـ Network.
- Application Servers، Database Servers، Middleware بينهم ترجمة (Orchestration) لو كل واحد بلغة مختلفة.
- ✅ **1.2.3**: لازم **Network Diagram** دقيق ومحدث.
- ✅ **1.2.4**: لازم **Data-Flow Diagram** دقيق ومحدث (بيوضح إزاي الداتا بتتحرك من مكان لمكان).
- ✅ **1.2.5**: كل Service / Protocol / Port مسموح بيه لازم يكون: **Identified، Approved، ولهم Business Need محدد**.
- ✅ **1.2.6**: الـ Security Features للخدمات والبروتوكولات والبورتات اللي بتتستخدم لازم تكون متعرفة ومعمولها Configuration.
- ✅ **1.2.7**: **Firewall Rules Review كل 6 شهور** (مرة كل 6 شهور على الأقل).
  - **بتراجع فيها إيه؟**
    - Unnecessary rules (رولز مش محتاجينها).
    - Clear-text services (خدمات بتبعت الداتا غير مشفرة).
    - Any-to-Any rules (رول بتسمح بأي Source لأي Destination).
    - Justification per rule (كل رول لازم يكون ليها تبرير: Source، Destination، Port).
  - المحاضر قال: الأدمن لو عامل Access List "Source: any, Destination: any, Port: any" ده معناه إن الـ Firewall شبه مش موجود.
- ✅ **1.2.8**: ملفات الـ Configuration الخاصة بالـ NSCs لازم تكون **محمية من الوصول غير المصرح بيه**، ولازم تبقى متطابقة مع الـ Configuration الشغالة (Keep consistent with active configuration).

**مثال الـ FTP (Port 21) اللي المحاضر شرحه:**
- الرول: Source = Switch، Destination = Visa، Port = 21 (FTP).
- ⚠ المحاضر قال: "للوهلة الأولى ده Bad، بس مش هقول Bad غير لما أحقق".
- الأسئلة اللي لازم تتسأل:
  1. هل فيه Justification؟ (من 1.2.5)
  2. هل البروتوكول Clear-text ولا لأ؟
- ⚠ المحاضر قال إن Visa بتشتغل بـ FTPS (FTP over TLS) على البورت 21، ومعاها Certificate، فبيبقى مشفر. ده محتاج تأكيد بالـ Visa specs، و⚠ الكلام ده في التفريغ مش واضح 100%.
- **الخلاصة:** الـ Port وحده مش بيحدد Clear-text ولا لأ؛ المهم البروتوكول اللي فوقه.

### 1.3 Inbound / Outbound من وإلى الـ CDE (Requirement 1.3)

- ✅ **1.3.1**: الـ Inbound للـ CDE: مسموح بس بالـ Traffic الضروري، والباقي كله Deny صراحة.
- ✅ **1.3.2**: الـ Outbound من الـ CDE: نفس الفكرة، بس العكس (من الداخل للخارج).
- المحاضر شرح **Deny-All Policy**: Source = All، Destination = All، Service = All، Protocol = All. الفكرة إن الـ Firewall بيبدأ بـ Deny ثم بنفتح اللي محتاجينه بس.
- ⚠ المحاضر قال إن الـ Deny-All بيتحدث بـ Categories (زي Blocking Sites بتحديث دوري). ده شرح عملي، محتاج تأكيد إن ده الاستخدام المقصود في المعيار.

### 1.4 Trusted ↔ Untrusted + الـ Wireless (Requirement 1.3.3 و1.4)

- ✅ **1.3.3 (Wireless)**: لازم يكون فيه NSC بين **كل** الـ Wireless Networks والـ CDE، حتى لو الـ Wireless نفسه مش CDE.
  - كل الـ Wireless Traffic لـ CDE: **Deny by default**.
  - المحاضر قال: الـ Access Point نفسه بيتعمل له Management من خلال Wireless Controller، وده لازم يبقى تحت Firewall.
  - ⚠ المحاضر قال: الـ Wireless مش لازم يكون عند كل بنك، بس لو عنده يبقى ليه Firewall ديديكيتد.
- ✅ **1.4.1**: NSCs بين الـ Trusted والـ Untrusted.
- ✅ **1.4.2**: الـ Inbound من الـ Untrusted للـ Trusted: مسموح بس للحاجات اللي مصرح لها تكون Public.
- ✅ **1.4.3**: **Anti-spoofing** (منع الـ IP Spoofing).
- ✅ **1.4.4**: **Components اللي بتخزن Cardholder Data مش متوصلة مباشرة من الـ Untrusted Networks**.
  - المحاضر ذكر Core Banking بيتكلم مع MQ (Message Queue) عشان يقلل الاتصال المباشر.
  - ⚠ المحاضر قال إن الـ Message Queue (MQ) بيبقى تحت Security Layer، ومعظم البنوك ماتفعلش الـ Encryption على الـ Internal Communication عشان الأداء.
- ✅ **1.4.5**: الـ IP Addresses الداخلية **مش لازم تتكشف** للـ Untrusted (زي NAT).

### 1.5 الأجهزة المتصلة بـ Internet والـ CDE في نفس الوقت (Requirement 1.5)

- ✅ **1.5.1**: لازم يكون فيه Security Controls على أي جهاز (شركة أو موظف) بيتصل بـ Untrusted (زي الـ Internet) وبـ CDE في نفس الوقت.
- الـ Security Controls اللي المحاضر ذكرها: IPS، IDS، Anti-Malware، Ransomware Prevention، DDoS Prevention، Personal Firewall.
- ⚠ المحاضر شرح **BYOD** (Bring Your Own Device) بمثال: الموظف بيتفرج على يوتيوب من اللابتوب بتاعه على الشبكة، وبعدين يتصل بالسيستمز الداخلية. ده Risk.
- المحاضر قال: الجهاز ده ممكن يتعمل له **Jump Server** (Access Point ليه) بدل ما يتصل مباشرة بالـ CDE.
- **الفكرة الأساسية:** الجهاز اللي متصل بالإنترنت والـ CDE في نفس الوقت = **Dual-homed** = لازم كنترولز أكتر.

---

## 2. Segmentation و Scoping (من تسجيلات الـ Segmentation والـ Scope)

### 2.1 تعريفات (Scope)
- **CDE** = Cardholder Data Environment (البيئة اللي فيها داتا الكارت).
- **Non-CDE** = متصلة بالـ CDE بس مش فيها داتا كارت.
- **Out-of-Scope** = مالهاش أي علاقة بالـ CDE.
- ✅ **Segmentation** (تقسيم) بيقلل الـ Scope، بس لازم يتثبت بالتست.

### 2.2 الـ Segmentation Penetration Test (المحاضر شرحه)
- الفكرة: الـ Pentester بيحاول يوصل من **Out-of-Scope** للـ **CDE**. لو اتقفل = الـ Segmentation شغال.
- **Port Scan Timeout:** لو الـ Scan اتقفل بـ Timeout، ده ممكن يعني إن الـ Port **Filtered** (الـ Firewall بيقفله)، بس لازم تتأكد مع فريق الشبكة.
- ⚠ المحاضر قال: "مش بالضرورة الـ Timeout يعني Segmented"، والتأكيد بيكون مع Network Team.

### 2.3 Sampling (أخذ عينات)
- المحاضر قال: لو عندك **10 segments → تاخد 5**، ولو **20 segments → تاخد 4 أو 5**.
- ⚠ **مش متأكد من الرقم ده في المعيار**. الحاجة اللي المحاضر قالها إن "Risk بيزيد → Sample بيزيد". لازم تتأكد من الـ Requirement 11.4 في الـ PDF قبل ما تعتمد عليه.

### 2.4 Segmentation Report
- ⚠ المحاضر قال: **Segmentation Report مش Mandatory في PCI**؛ ده Policy مش Requirement. (ده كلام المحاضر، ويتراجع بالـ PDF قبل الاعتماد.)

---

## 3. الـ Activities (الأنشطة اللي المحاضر قالها — 7 أنشطة)

المحاضر قال إن الـ Assessment فيه **7 أنشطة**:
1. Wireless Scan
2. Internal Network Penetration Test
3. External Network Penetration Test
4. Internal Vulnerability Scan
5. External Vulnerability Scan
6. Segmentation Penetration Test
7. Application Penetration Test

- المحاضر قال: الـ Assessment بيتعمل **كل 6 شهور** للـ Firewall Review (من 1.2.7)، وبيتعمل Scan مع Scan.
- ⚠ **عدد الأنشطة (7) والـ Frequency** محتاجين تتأكد من المعيار (Requirement 11).

---

## 4. Vulnerability Management وCompensating Control

### 4.1 لو في Vulnerability مش قادر تعمل لها Remediation
- المحاضر ضرب مثال: جهاز **End of Life (EOL)** ومعموله Support انتهى.
- **الحل:** Compensating Control:
  1. Restrict Access (قيّد الوصول).
  2. Limit Path (قلل المسار).
  3. Log & Monitor.
- ✅ مع الـ Compensating Control لازم:
  - **Targeted Risk Analysis**.
  - **Risk Acceptance Memo** للـ Board (Minutes of Meeting، وتتعمل من QSA أو Consultant).
- ⚠ المحاضر قال: "لازم الـ QSA أو الـ Consultant يعمل الـ Risk Analysis دي". ده محتاج تأكيد: المعيار بيقول إن التحليل والـ Approval بتاعه بيكون تحت مسؤولية الـ Entity، مش بالضرورة QSA.

### 4.2 Methodology لـ Vulnerability Management
- المحاضر قال: لازم يكون فيه **Policy + Methodology** مكتوب للـ Vulnerability Scans والـ Pentests.

---

## 5. الخطوات المهمة من السبورات والشرايح (الـ 12 صورة)

> طلبك: "خد منها الخطوات المهمة". الجزء ده بيلخص اللي في `Whiteboard_And_Slides_Batch_Transcription.md`، مع تحديد اللي مهم في PCI DSS.

### 5.1 دورة حياة الكارت (Card Lifecycle) — 8 خطوات
1. **Issuance** (الإصدار).
2. **Delivery** (التوصيل).
3. **Activation & Set PIN** (التفعيل وتعيين الـ PIN).
4. **Authorization**:
   - Card Present (الكارت موجود قدام التاجر).
   - Card Not Present (زي الإنترنت).
5. **Settlement & Reconciliation** (التسوية والمطابقة).
6. **Fraud** (الاحتيال).
7. **Chargeback / Claim** (الاسترداد / الشكوى).
8. **Call Centre** (مركز الاتصال).

- **9 Channels**: IPN، Online / Mobile.

**الربط بالـ PCI DSS:**
- Issuance و Personalization → **HSM** (Pre-personalization و Personalization). ده مرتبط بـ PIN و Key Management.
- Authorization → الـ CDE بيبدأ هنا.
- Settlement → تقارير وداتا، ولازم تتحكم فيها بالـ Requirement 3.

### 5.2 معمارية تشغيل البنك (الـ Systems اللي على السبورة)
- **Pre-personalization → HSM** و **Personalization → HSM**.
- **CMS** (Card Management System) و **Switch** و **HSM**.
- **Visa Base / Mastercard File Express / MIP / VIP** (شبكات الدفع).
- **ATM** (Aptra، Vision، Exchange، Solidgro ⚠).
- **POS** (Tr1 S ⚠).
- **IVR** (Agent، Call manager).
- **Online / Mobile** و **IPN**.
- **ACH** و **Collection**.
- ⚠ كلمات عديدة مش واضحة في التفريغ.

### 5.3 شريحة ATM PIN Flow (مع الـ Trust Boundaries) — مهمة جداً للـ PIN والـ PCI DSS
```
[ATM PIN-entry device]  ──(Encrypted PIN block + transaction ref)──▶  [Bank ATM switch]
   (Secure device boundary)                                     (Acquiring administration)
                                                                              │
                                                                              ▼
                                                                    [Acquiring HSM]
                                                               (Secure crypto boundary)
                                                                              │
                                                 (Translated encrypted PIN block)
                                                                              ▼
                                                                [Network processor]
                                                          (Payment-network responsibility)
                                                                              │
                                                                              ▼
                                                                    [Issuer switch] ──▶ [Issuer HSM]
                                                                              ◀── verification result
```
- **الفكرة:** الـ PIN بيتشفر من الـ ATM، ويفضل مشفر لحد الـ HSM. الـ HSM بيترجم الـ PIN Block من مفتاح لمفتاح (Translation) من غير ما يكشف الـ PIN.
- **Status فقط** بيروح بين الـ Device والـ Switch.
- الـ Legend بيقول: Evidence device inventory، Approved flow and zone mapping، Sanitized audit events، Responsibility agreement.

### 5.4 Systems Controls Map (السبورة رقم 12)
- **الأنظمة (Systems)**: Windows، Linux، Unix (AIX، HP-UX، Solaris)، AS400، HP-NonStop، z/OS.
- **قواعد البيانات (DB)**: Oracle، SQL Server، PostgreSQL، MongoDB، MySQL، DB2 ⚠.
- **Services / Controls**: AD، DHCP، DNS، IAM، PAM، NTP، Monitoring، Backup، AV/EDR، Patch، VA، SIEM، FIM، Firewall/Network، WAF، IPS/IDS، MFA.
- **Scope**: دوائر (Out، Non-CDE، CDE).
- **قائمة الضوابط (من اليمين)**: 1 Identification، 2 Authentication، 3 Authorization، 4 Patches، 5 Hardening (مع NTP)، 6 Audit (enabled/disabled)، 7 Audit policy، 8 SIEM.
- ⚠ اللي مش واضح: كلمة "sample?" في بند 5، وكلمة "SEIM" اتكتبت بالغلط في السبورة (الصحيح SIEM).

### 5.5 شرايح "Security" المكملة (مش مباشرة PCI DSS، بس مرتبطة بالـ Tokenization)
- **Apple Pay**: الكارت بيتخزن كـ **DAN (Device Account Number)** في الـ chip. الـ DAN هو اللي بيروح للـ E-commerce والبنك.
- **Google Pay**: الكارت بيتخزن على **سيرفر Google**، والتاجر بياخد **Payment Token**.
- **الفرق**: Apple بتخزن على الجهاز، Google بتخزن على السيرفر. الاتنين بيستخدموا Token بدل الـ PAN الحقيقي.
- ✅ ده مرتبط بالـ Requirement 3 (تقليل تخزين الـ PAN).

### 5.6 شرايح Ecosystem والـ BCM (مرتبطة بالـ BCM، مش PCI مباشرة)
- **Delta Gate Bank Ecosystem**: البنك في النص، مع Card switch و Core ledger و Payment hub وExternal card processor وExternal payment network وTelecom carrier.
- **Legend**: depends on (سهم أسود)، supports (سهم أزرق متقطع).
- **Escalation & Activation swimlane (fictional)**: Monitoring → Duty incident manager → Crisis leader → Technology & business recovery teams. Steps: 1 Notify، 2A/2B (criteria met/not met)، 3 Declares activation، 4 Report constraints back.
- **Crisis communication flow (fictional)**: Crisis coordinator بيحتفظ بـ single fact base و decision log. التقارير اللي مش متأكد منها بتتحجز للتحقق.

---

## 6. ملاحظات الدراسة (Quick Revision)

- **Requirement 1 في جملة:** "شبكة مقسّمة، Firewall بيبدأ بـ Deny، كل رول لها تبرير، ومراجعة كل 6 شهور."
- **أهم 5 أرقام اتأكدت من الـ PDF:** 1.2.3 (Network diagram)، 1.2.4 (Data-flow)، 1.2.5 (Services allowed)، 1.2.7 (Review كل 6 شهور)، 1.3.3 (Wireless).
- **أهم فرق تفهميه:** Defined vs Customized vs Compensating Control.
- **أهم فكرة في الـ Segmentation:** Port Scan Timeout ≠ بالضرورة Segmentation؛ لازم تتأكد مع الشبكة.
- **Card Lifecycle:** 8 خطوات + Channels 9.

---

## 7. الحاجات اللي لسه محتاجة تأكيد (⚠)

| # | الحاجة | السبب |
|---|---|---|
| 1 | عدد الـ Segments للـ Sample (10→5، 20→4/5) | قول المحاضر، مش متأكد من المعيار |
| 2 | إن Visa بتستخدم FTPS على البورت 21 | قول المحاضر، التفريغ فيه غلط محتمل |
| 3 | إن الـ Segmentation Report مش Mandatory | قول المحاضر، لازم تتراجع بالـ PDF |
| 4 | إن QSA هو اللي بيعمل Risk Analysis للـ Compensating | محتاج تأكيد من نص المعيار (Appendix B و Requirement 12) |
| 5 | عدد الـ 7 Activities والـ Frequency | محتاج تراجع Requirement 11 |
| 6 | الكلمات الغامضة في السبورة (Aptra، Solidgro، DB2 ...) | خط يد |

---

## 8. الخطوة الجاية

- ✅ Requirement 1 خلص (من التسجيلات والـ PDF).
- ⏭ **Requirement 2** (الـ Hardening)، ثم **3** (Account Data)، ثم **4** ... لحد **12**.
- الملخص النهائي هيتجمع في ملف واحد بعد ما كل Requirement يتعمل.
