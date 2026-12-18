# PCI DSS — Requirement 6: تطوير وصيانة أنظمة وبرامج آمنة (Secure Systems and Software) — شرح مفصل

> **المصادر:** `PCI_Recording_Req6_Start_Bespoke_Custom_OffTheShelf`، `PCI_Recording_Req6_Environments_Separation_TestData`، `PCI_Recording_AppOwner_WAF`، `PCI_Recording_Req6_Vuln_Risk_PublicFacing_WAF`، `PCI_Recording_Req6_Secure_Dev_Training_Review`، `PCI_Recording_Req6_WAF_Learning_Superseded_PaymentScripts_Change`، `PCI_Recording_Req6_Changes_Manual_vs_Auto_Review_Evidence`، `PCI_Recording_Authenticated_vs_Unauthenticated_Scans_Pentest_ASV_Invalid_Scan` (الجزء الخاص بالـ Vulnerability Management)، `PCI_Recording_Pentest_Methodology_ServiceProvider_Frequency_ChangeDetection_Tamper` (الجزء الخاص بالـ Change detection).
> **الأسلوب:** "المحاضر قال" = كلام المحاضر مرتب. "معناه بالظبط" = شرح المصطلح. ⚠ = محتاج تأكيد أو التفريغ فيه غلط أو المحاضر متناقض. ✅ = متأكد من نص PCI DSS v4.0.1 (الأرقام 6.2.1 لـ 6.2.4، 6.3.1، 6.3.2، 6.4.1، 6.4.2، 6.4.3، 6.5.1 لـ 6.5.6 اتأكدت).

---

## 6.1 — المقدمة: الـ Requirement 6 بيتكلم عن إيه؟

### المحاضر قال
- الـ Requirement 6 بيتكلم عن **3 حاجات كبيرة**:
  1. **تطوير البرامج بشكل آمن** (Secure development).
  2. **إدارة الـ Vulnerabilities والـ Patches** (التحديثات الأمنية).
  3. **Change management** (إدارة التغيير).
- المحاضر قال: "البرامج اللي البنك بيستخدمها تنقسم لـ 3 أنواع، وكل نوع ليه مسؤولية مختلفة".

### معناه بالظبط
- **Secure development**: تطوير البرنامج مع مراعاة الأمان من أول مرحلة (Design → Code → Test → Release).
- **Vulnerability**: ثغرة في البرنامج أو الجهاز ممكن يستغلها المهاجم.
- **Patch**: تحديث أمني بيصلّح ثغرة معروفة.
- **Change management**: الإجراء اللي بيضمن إن أي تغيير في السيستم بيتم بشكل مُعتمد ومُوثّق.

---

## 6.2 — أنواع البرامج: Bespoke، Custom، Off-the-shelf

### المحاضر قال
- **In-house development (التطوير الداخلي)**: البنك بيطور البرنامج بنفسه من الصفر (Development house). المحاضر قال: "ده Software اتعمل من الصفر لحاجة البنك".
- **Bespoke software (مخصص)**: برنامج بيتعمل لبنك معين بواسطة Vendor، والبنك هو اللي بيحدد المتطلبات بتاعته.
- **Custom software / Off-the-shelf (جاهز)**: برنامج جاهز من Vendor، البنك بيشتريه ويستخدمه زي ما هو، أو بيعمله **Configuration** (ضبط) بس من غير تعديل في الكود. المحاضر مثال: WhatsApp.
- المحاضر قال: "الـ Off-the-shelf الـ Vendor هو المسؤول عن الكود، والبنك مسؤول عن الـ Configuration والـ Patching بتاعه".
- ⚠ المحاضر خلط بين "Bespoke" و"Custom" في أكتر من مكان، والتعريف الدقيق متوضح في الـ Glossary للـ PCI SSC.

### معناه بالظبط
- ✅ **6.2.1**: "Bespoke and custom software are developed securely, based on industry standards and/or best practices for secure development."
- **Industry standards** (معايير الصناعة): زي OWASP أو NIST أو SANS.
- **Vendor**: الشركة اللي بتعمل البرنامج.
- **Configuration**: ضبط إعدادات البرنامج بدون تغيير الكود.

---

## 6.3 — الـ Environments (البيئات): Development، Pre-production، Production

### المحاضر قال
- في **3 بيئات**:
  1. **Development / Test environment**: البيئة اللي المطورين بيشتغلوا فيها وبيجربوا. المحاضر قال: "فيها كل حاجة بتتعمل من غير أي ريكويرمنتس، Dummy data، وممكن ما يكونش فيها أي Security controls".
  2. **Pre-production / Staging**: نسخة مطابقة للـ Production (نفس الـ Version، نفس الـ Configuration)، والاختبار النهائي بيتعمل فيها.
  3. **Production (الإنتاج)**: البيئة الحية، والعملاء بيستخدموها، وفيها **Live card data**، ولازم تتحمي بكل الكنترولز.
- المحاضر قال: "الـ Pre-production لازم تبقى **Identical** للـ Production، عشان الاختبار يطلع نتيجة حقيقية".
- المحاضر قال: "**Separation of duties** (فصل الواجبات): اللي بيكتب الكود مش هو اللي بيختبره في الـ Production، والمطور مش ليه Access على الـ Production".
- المحاضر قال: "**Live PAN** ممنوع يتعمل له Copy في الـ Test environment (الـ Dummy data بس)".
- المحاضر قال: "الـ Test accounts (حسابات الاختبار) لازم تتشال قبل ما السيستم يدخل Production".

### معناه بالظبط
- ✅ **6.5.3**: "Pre-production environments are separated from production environments and the separation is enforced with access controls."
- ✅ **6.5.4**: "Roles and functions are separated between production and pre-production environments to provide accountability."
- ✅ **6.5.5**: "Live PANs are not used in pre-production environments, except where those environments are included in the CDE and protected in accordance with all applicable PCI DSS requirements."
- ✅ **6.5.6**: "Test data and test accounts are removed from system components before the system goes into production."
- **Dummy data**: داتا وهمية، مش حقيقية.
- **Access controls**: التحكم في الصلاحيات.
- **Accountability (المساءلة)**: إن كل حد يكون ليه دور واضح ومحدد.

> **ملاحظة من المحاضر:** "لو الـ Test environment فيها Live data، يبقى هي زي الـ Production في الـ Scope، ولازم تتحمي بنفس الكنترولز".

---

## 6.4 — Vulnerability Management (إدارة الثغرات) ✅ 6.3.1 و 6.3.2

### المحاضر قال
- **Identify** (التحديد): الثغرات لازم تتحدد باستمرار من مصادر موثوقة (Vendor advisories، CVE databases، Scan results).
- **Rank** (التصنيف): كل ثغرة لازم تتصنف حسب الـ Risk: **Critical / High / Medium / Low**.
  - المحاضر قال: التصنيف بيتعمل بـ **CVSS** + **موقع الـ Asset** (Asset position) — يعني الثغرة في سيرفر على الإنترنت أخطر من ثغرة في جهاز داخلي.
- **Patch timeline** (الجدول الزمني للـ Patch):
  - **Critical و High**: لازم يتركب **خلال شهر** من الإصدار (✅ 6.3.3).
  - **Medium و Low**: حسب الـ Target risk analysis وفي مدة محددة (3 أو 6 أو 12 شهر).
- المحاضر قال: "لازم يكون فيه **Inventory** (جرد) للـ Software: البرامج اللي البنك صنعها، والـ Third-party components (المكتبات والبرامج الخارجية) اللي دخلت جوه الكود".
- المحاضر قال: "الـ Patch لازم يتوثق (Documented) ويتحدد إمتى اتعمل".

### معناه بالظبط
- ✅ **6.3.1**: "Security vulnerabilities are identified and managed as follows: new vulnerabilities are identified using industry-recognized sources; vulnerabilities are assigned a risk ranking."
- ✅ **6.3.3**: "All system components are protected from known vulnerabilities by installing applicable security patches/updates as follows: patches for critical vulnerabilities (identified according to the risk ranking process at 6.3.1) are installed within one month of release."
- **CVSS (Common Vulnerability Scoring System)**: نظام تصنيف الثغرات بالرقم من 0 لـ 10.
- **Asset position**: موقع الجهاز في الشبكة. ✅ المعيار بيطلب إن الـ Ranking يكون مبني على الـ Risk، ومش بس CVSS.
- **Third-party component**: مكتبة أو برنامج من طرف تالت جوه الكود (زي Log4j).
- **SBOM (Software Bill of Materials)**: قايمة بكل المكونات. ⚠ المحاضر ما ذكرهاش بالاسم، بس الـ 6.3.2 بيطلب الـ Inventory ده.

---

## 6.5 — Secure development (التطوير الآمن) ✅ 6.2.1 لـ 6.2.4

### المحاضر قال
- **Security in each stage** (الأمان في كل مرحلة): لازم الأمان يتضاف في كل مرحلة من مراحل التطوير (Requirements → Design → Coding → Testing → Release).
- **Encryption and authentication**: الكود لازم يستخدم **Strong encryption** (تشفير قوي)، والـ Authentication لازم يتوافق مع متطلبات PCI. المحاضر قال: "ما ينفعش تعمل Application من غير Username و Password".
- **Logging**: الـ Logs لازم تتعمل للأحداث المهمة.
- **Source code review** (مراجعة الكود): قبل الـ Release لازم الكود يتراجع للأخطاء الأمنية.
  - المحاضر فرّق بين **Security code review** و**Quality code review**: الـ Quality بيتأكد إن الـ Function شغال، والـ Security بيتأكد إن الكود آمن.
- **Training** (التدريب): الـ Developers اللي بيشتغلوا على Bespoke و Custom software لازم يتدربوا **كل 12 شهر** على Secure development، مرتبط باللغة اللي بيستخدموها (Java مثلاً).
- **Security testing tools**: الـ Developer لازم يعرف يستخدم أدوات زي Vulnerability scanner أو Static analysis.
- المحاضر قال: "الـ Software image (صورة البرنامج بعد الـ Build) لازم تتخزن بشكل آمن (مشفرة في الـ Repository)".

### معناه بالظبط
- ✅ **6.2.2**: "Software development personnel working on bespoke and custom software are trained at least once every 12 months."
- ✅ **6.2.3**: "Bespoke and custom software is reviewed prior to being released into production or to customers, to identify and correct potential coding vulnerabilities."
- ✅ **6.2.4**: "Software engineering techniques or other methods are defined and in use by software development personnel to prevent or mitigate common software attacks (e.g., injection, XSS, buffer overflow)."
- **SAST (Static Application Security Testing)**: فحص الكود بدون تشغيل.
- **DAST (Dynamic)**: فحص التطبيق وهو شغال.
- **OWASP Top 10**: قايمة بأكتر 10 أنواع هجمات شيوعًا على تطبيقات الويب.
- **XSS (Cross-site scripting)**: الهاكر يحط كود JavaScript في الـ Input، والـ Browser بينفذه.
- **SQL Injection**: الهاكر يكتب أوامر SQL في الـ Input عشان يقرا أو يعدل الداتابيز.
- ⚠ المحاضر شرح الـ XSS بمثال "بيوديه لـ Link تاني"، وده تبسيط، والشرح الصح إن الكود بيتنفذ في المتصفح.

---

## 6.6 — Change Management (إدارة التغيير) ✅ 6.5.1 و 6.5.2

### المحاضر قال
- كل تغيير في الـ **Production** لازم يكون ليه:
  1. **Reason** (سبب) ووصف واضح.
  2. **Security impact documentation** (توثيق الأثر على الأمان).
  3. **Approval** (موافقة) من مسؤول مُخوّل.
  4. **Testing** (اختبار) قبل الـ Production.
  5. **Rollback procedure** (طريقة الرجوع للوضع القديم).
- المحاضر قال: "**Major change**" (تغيير كبير) لازم يتعمل له **Pentest + Vulnerability scan + Code review**. و"**Minor change**" (تغيير صغير زي تغيير لوجو) ممكن يتعمل له Review بس.
- المحاضر قال: "بعد أي **Significant change** لازم تتأكد إن كل الـ PCI requirements المطبقة لسه شغالة".

### معناه بالظبط
- ✅ **6.5.1**: "Changes to all system components in the production environment are made according to established procedures that include: reason for the change، security impact، documented approval، testing، and roll-back procedures."
- ✅ **6.5.2**: "Upon completion of a significant change, all applicable PCI DSS requirements are confirmed to be in place on all new or changed systems and networks."
- **Significant change**: تغيير ليه تأثير على الـ Scope أو الأمان (زي إضافة Firewall rule جديدة للـ CDE).
- **Rollback**: الرجوع للوضع اللي كان قبل التغيير لو حصلت مشكلة.
- **Pentest بعد Major change**: ✅ 11.4.x بيطلب pentest بعد التغيير الكبير في الـ Segmentation والـ Network.

---

## 6.7 — Public-facing Web Applications و WAF ✅ 6.4.1 و 6.4.2

### المحاضر قال
- **Public-facing web application** = تطبيق ويب مفتوح للإنترنت (زي Mobile banking web أو Online payment page).
- **الحماية المطلوبة**: 1) **WAF** (Web Application Firewall)، أو 2) **Code review** كل فترة.
- المحاضر شرح الـ WAF: "بيشوف الـ Requests قبل ما توصل للتطبيق، ولو فيها كود خبيث بيقفها".
- **Learning mode vs Blocking mode**: المحاضر قال: "الـ WAF بيتعلم السلوك الطبيعي للتطبيق (Learning mode) لشهر أو شهرين، وبعدين يتحول لـ Blocking mode ويطبق الـ Rules".
- المحاضر قال: "الـ WAF Rules لازم تتراجع وتتحدث كل فترة زي الـ Firewall".
- المحاضر قال: "الـ **Application Owner** (صاحب التطبيق) هو اللي بيحدد الـ Rules، والـ IT بيطبقها".
- المحاضر قال: "كل Event (هجوم، Fraud، Phishing) على التطبيق لازم يتعمل له Log ويتبلغ عنه فوراً (Alert)".

### معناه بالظبط
- ✅ **6.4.1**: "For public-facing web applications, new threats and vulnerabilities are addressed on an ongoing basis and these applications are protected against known attacks as follows: either reviewing the application using manual or automated code review, or installing an automated technical solution (WAF)."
- ✅ **6.4.2**: "For public-facing web applications, an automated technical solution is deployed that continually detects and prevents web-based attacks."
- **WAF**: ✅ حل تقني آلي بيكشف ويمنع الهجمات على الويب.
- **Learning mode**: الـ WAF بيتعلم ومايوقفش حاجة (ترانسبرنت).
- **Blocking mode**: الـ WAF بيوقف الـ Requests الخبيثة.
- **Application owner**: الشخص المسؤول عن التطبيق من ناحية البيزنس.

> ⚠ **تغيير في المعيار (المحاضر قال):** المحاضر قال إن الـ 6.4.1 "هيتشال وبيتحل محله 6.4.2 بعد 31 مارس 2025"، وده بيتكرر في التسجيل. ✅ الـ 6.4.1 والـ 6.4.2 موجودين في المعيار v4.0.1، والـ 6.4.2 بيطلب WAF آلي بشكل مستمر. ⚠ محتاج تتأكد من تاريخ الـ "future-dated requirement" في الـ PDF.

---

## 6.8 — Payment page scripts (السكربتات في صفحة الدفع) ✅ 6.4.3

### المحاضر قال
- الـ **Payment page** (صفحة الدفع) بتحمّل سكربتات (JavaScript) في المتصفح بتاع العميل.
- السكربت ممكن يتغير ويسرق بيانات الكارت (زي حادثة **Magecart**)، والعميل ما يحسش بحاجة.
- المحاضر قال: "لازم تعمل **Inventory** لكل السكربتات، وتتأكد إنها **Authorized**، وإن الـ **Integrity** (سلامتها) متحققة".
- المحاضر قال: "الـ **Integrity check** زي ما الـ Subresource Integrity (SRI) بيعمل: الـ Hash للسكربت بيتقارن، ولو اتغير، ما يتنفذش".
- المحاضر قال: "الـ Payment links (روابط الدفع) كمان لازم تكون Authorized وMonitored".
- المحاضر قال: "لازم تعمل **Change detection** على الـ Payment page، ويتراجع أسبوعيًا على الأقل (Weekly) أو حسب الـ TRA".

### معناه بالظبط
- ✅ **6.4.3**: "All payment page scripts that are loaded and executed in the consumer's browser are managed as follows: an inventory of scripts، authorization، integrity assurance."
- ✅ **11.6.1** (الـ Tamper detection): "A change- and tamper-detection mechanism is deployed to alert personnel to unauthorized modifications (including indicators of compromise, changes, additions, and deletions) to the HTTP headers and the contents of payment pages."
- **Magecart**: نوع هجوم بيحقن سكربت خبيث في صفحة الدفع.
- **Subresource Integrity (SRI)**: تقنية بتتأكد إن السكربت اللي اتحمل هو نفس اللي اتوقع.
- **Inventory**: قايمة بكل السكربتات وأماكنها.

---

## 6.9 — Pentest و Scans و الـ ASV (من التسجيلات المرتبطة)

### المحاضر قال
- **Vulnerability scan**: لازم يكون فيه scan داخلي وخارجي كل 3 شهور.
- **ASV scan** (خارجي): لازم شركة **معتمدة من PCI** (ASV).
- **Pentest** (داخلي وخارجي): مرة كل سنة، وبعد أي Significant change.
- المحاضر قال: "الـ Pentest لازم يكون ليه **Methodology** موثقة، ومطبقة، وفيها Scope وDate".
- المحاضر قال إن الـ **Authenticated scan** (بـ username/password) بيطلع ثغرات أكتر من الـ **Unauthenticated scan**.
- المحاضر قال: "لو فيه ASV scan ومفيش Finding، ممكن يتعمل **Invalid scan** لو الـ IP مش public".

### معناه بالظبط
- **Authenticated scan**: الـ Scanner بيدخل بحساب فيه صلاحيات، فيشوف الـ Patches والـ Configs الداخلية.
- **Unauthenticated scan**: الـ Scanner بيفحص من بره زي الهاكر.
- **ASV (Approved Scanning Vendor)**: شركة معتمدة من PCI SSC للفحص الخارجي.
- **Invalid scan**: الـ Scan اللي مش مطابق للشروط (زي عمل الـ Scan من الداخل ومعاه credentials عشان يتعد على الـ External).
- ✅ **11.3.1 / 11.3.2**: المعيار بيطلب الـ Scans كل 3 شهور.

---

## 6.10 — Change Detection و Tamper Detection (من تسجيل Pentest_Methodology)

### المحاضر قال
- الـ **Critical file comparison** لازم يتعمل **مرة في الأسبوع على الأقل**: بتقارن الـ Current file مع الـ Baseline، عشان تتأكد إنهم متطابقين.
- لو فيه تغيير غير مصرح، لازم يتعمل **Alert** فوراً.
- المحاضر قال: "الـ Change detection ده زي الـ File integrity monitoring (FIM)".

### معناه بالظبط
- ✅ **11.5.2**: Change-detection mechanism بيتعمل comparison للـ Critical files مرة في الأسبوع على الأقل.
- **FIM (File Integrity Monitoring)**: برنامج بيراقب الملفات ويبلغ لو اتغيرت.
- **Baseline**: الحالة المرجعية النظيفة للملف.

---

## 6.11 — ملخص الـ Requirement 6 (المراجعة)

| الموضوع | المطلوب | المعيار (✅) |
|---|---|---|
| Secure development | بناءً على معايير الصناعة | 6.2.1 |
| Developer training | كل 12 شهر | 6.2.2 |
| Source code review | قبل الـ Release | 6.2.3 |
| Software engineering techniques | مانعة لهجمات زي XSS وSQL injection | 6.2.4 |
| Vulnerability identification | مصادر موثوقة + Risk ranking | 6.3.1 |
| Inventory | للـ Software والـ third-party | 6.3.2 |
| Critical patches | خلال شهر من الإصدار | 6.3.3 |
| Public web apps | WAF أو code review | 6.4.1 / 6.4.2 |
| Payment page scripts | Inventory + Authorization + Integrity | 6.4.3 |
| Change management | سبب + تأثير + موافقة + اختبار + Rollback | 6.5.1 |
| Significant change | تأكيد الـ PCI requirements | 6.5.2 |
| Environments | Separation + Access control | 6.5.3 |
| Roles | Separation | 6.5.4 |
| Live PANs | ممنوعة في الـ Test | 6.5.5 |
| Test data | تتشال قبل الـ Production | 6.5.6 |

---

> **الخطوة الجاية:** Requirement 7 (تقييد الوصول بناءً على الحاجة: Least Privilege).
