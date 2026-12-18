# PCI DSS — Requirement 2: الإعدادات الآمنة للـ Systems (Secure Configuration) — شرح مفصل

> **المصادر:** `PCI_Recording_Req2_Complete`، `PCI_Recording_Hardening_Audit`، `PCI_Recording_InsecureServices`، `PCI_Recording_CIS_Benchmarks_PrimaryFunction_UID0`، `PCI_Recording_Cisco_DefaultAccounts_Banner_Windows_Checks`، `PCI_Recording_DoS_ConfigReview`، `PCI_Recording_RemoteMFA_MFAHardening_ServiceAccounts_Interactive_Logs`، `PCI_Recording_Auditor_Req2`.
> **الأسلوب:** "المحاضر قال" = كلام المحاضر مرتب. "معناه بالظبط" = شرح المصطلح. ⚠ = محتاج تأكيد أو التفريغ فيه غلط. ✅ = متأكد من نص PCI DSS v4.0.1 (أرقام 2.2.1 لـ 2.2.7 و2.3.1 و2.3.2 اتراجعت).

---

## 2.1 — المقدمة: ليه الـ Requirement 2 مهم؟

### المحاضر قال
- الـ Requirement 2 بيقول: **كل System Component لازم يتضبط بشكل آمن**، مش بالإعدادات الافتراضية اللي جت مع الجهاز.
- المحاضر قال: "الـ Default configuration" هو أول حاجة الهاكر بيجربها؛ عشان كده لازم تتغير.
- المحاضر شرح الفرق بين **Hardening** (تأمين الجهاز) و**Configuration Standard** (المكتوب اللي بيحدد إزاي الجهاز يتأمن).
- المحاضر ذكر إن الـ Auditor (المدقق) مش بيقدر يشوف كل حاجة، فبيعتمد على **Interview + Document + Observation** (المقابلة + الأوراق + الملاحظة).

### معناه بالظبط
- **Hardening**: تقليل سطح الهجوم بإزالة الخدمات غير الضرورية، وتغيير الإعدادات الافتراضية، وتفعيل التسجيل (Logging).
- **Configuration Standard**: وثيقة مكتوبة بتقول الإعدادات المطلوبة لكل نوع جهاز.
- **Default Account**: حساب جاي مع الجهاز بكلمة سر معروفة (زي admin/admin).

---

## 2.2 — Configuration Standards (المعايير المكتوبة)

### المحاضر قال
- الـ Standard لازم يكون **Covers all system components** (يغطي كل الأجهزة).
- لازم يعالج **كل الـ Vulnerabilities المعروفة**.
- لازم يكون **Consistent with industry-accepted hardening standards** (متوافق مع معايير الصناعة المعترف بيها، زي **CIS Benchmarks** أو توصيات الـ Vendor).
- لازم يتحدث لما يطلع Vulnerability جديدة.
- لازم يتطبق **قبل** ما الجهاز يتوصل بالـ Production، أو فورًا بعده، ولازم يتأكد إنه اتطبق.
- المحاضر قال: "الـ CIS Benchmark" بيغطي أغلب الأنظمة (Windows، Linux، AIX، HP-UX، Cisco...).

### معناه بالظبط
- ✅ **2.2.1**: "Configuration standards are developed, implemented, and maintained to: cover all system components، address all known security vulnerabilities، be consistent with industry-accepted hardening standards، be updated as new vulnerability issues are identified، be applied when new systems are configured."
- **CIS Benchmark**: مجموعة معايير Hardening من مؤسسة CIS، مكتوبة لكل نظام.
- **Vendor hardening guide**: الدليل اللي بيكتبه المصنع لمنتجه.
- ⚠ المحاضر قال إن PCI "بتعتبر CIS 100% هاردنج"، ده غير دقيق: المعيار بيقول "industry-accepted" (أي معيار معترف بيه)، وCIS واحد منهم.

---

## 2.3 — Primary Function (وظيفة أساسية واحدة لكل جهاز)

### المحاضر قال
- **Primary function** = الوظيفة الأساسية للجهاز. المحاضر قال: "لو السيرفر عليه Operating System، وApplication، وDatabase، ده **مش مقبول**".
- الفكرة: لو السيرفر وقع، المفروض يقع وظيفة واحدة بس، مش الكل.
- المحاضر شرح: الـ Functions اللي محتاجة **Security levels مختلفة** لازم تتفصل.

### معناه بالظبط
- ✅ **2.2.3**: "Primary functions requiring different security levels are managed as follows: Only one primary function exists on a system component."
- **Security level**: مستوى الحماية المطلوب. الداتابيز محتاجة مستوى أعلى من سيرفر ويب مثلاً.

---

## 2.4 — Default Accounts (الحسابات الافتراضية)

### المحاضر قال
- الـ Default accounts اللي جاية مع الجهاز **لازم تتغير**. لو هتستخدمها لازم الـ Password يتغير، ولو مش هتستخدمها لازم تتحذف أو تتعطل (Disable).
- المحاضر مثال: **Cisco switches** بيجي معاها user اسمه `admin` بكلمة سر معروفة. لازم يتغير الاسم والباسورد.
- المحاضر قال: "في الـ 2.1 (النسخة القديمة من المعيار) كان المطلوب Rename الـ default user".
- المحاضر شرح إن **SNMP community string** (زي `public`/`private`) لازم يتغير، و SNMP v3 هو المقبول.

### معناه بالظبط
- ✅ **2.2.2**: "Vendor default accounts are managed as follows: If the vendor default account(s) will be used, the default password is changed per Requirement 8.3.6 ... If not used, the account is removed or disabled."
- **SNMP v1/v2**: بيبعت الـ community string كـ Clear text. ⚠ المحاضر ذكر SNMP v2 أو v3؛ الـ v3 هو الآمن.
- **Rename**: تغيير اسم الحساب الافتراضي عشان المهاجم ما يعرفش اسمه.

---

## 2.5 — Security Features و Banner (التحذير عند الدخول)

### المحاضر قال
- لازم يكون فيه **Banner** (رسالة تحذير) قبل الـ Login، مثلاً: "This device belongs to Bank XYZ. Only authorized people have access..."
- المحاضر قال: الهدف إن لو حصل تحقيق بعد كده، ما يقولش "أنا ما كنتش أعرف إن ده ممنوع".
- المحاضر قال: "الـ Non-repudiation" (عدم الإنكار): الشخص مش يقدر يقول إنه ما كانش عارف.

### معناه بالظبط
- **Warning Banner**: رسالة قانونية بتتحط قبل الـ Login. ⚠ مش مرتبط برقم معين في معيار PCI DSS في التسجيل ده.
- **Non-repudiation**: إن الشخص مايقدرش ينكر إنه عمل الفعل. ده مرتبط بالـ Logging (Requirement 10).

---

## 2.6 — Insecure Services (الخدمات غير الآمنة) والـ Justification

### المحاضر قال
- **Insecure service** = خدمة بتبعت الداتا بدون تشفير (زي Telnet، FTP، SNMP v1/v2، HTTP).
- لو محتاجها بـ **Business need**، لازم:
  1. **Business justification** (تبرير مكتوب).
  2. **Additional security features** (ميزات أمان إضافية بتقلل الـ Risk).
- المحاضر مثال: Windows Server عمره انتهى (EOL) ومش قادر يتغير دلوقتي → يتحط **ورا Firewall** ما يوصلش للنت ولا النت يوصله، ويبقى Access List ضيقة. ده **Compensating Control** (بديل مؤقت).
- المحاضر قال: "مش documented بس؛ لازم يكون فيه Justification".
- المحاضر ذكر إن Windows فيه خدمات مفتوحة افتراضيًا (زي Themes service، وTime service، ومنها ما فيه ثغرات معروفة) لازم تتراجع.

### معناه بالظبط
- ✅ **2.2.4**: "Only necessary services, protocols, daemons, and functions are enabled, and all unnecessary functionality is removed or disabled."
- ✅ **2.2.5**: "If any insecure services, protocols, or daemons are present: business justification is documented، additional security features are documented and implemented that reduce the risk."
- **Service vs Port**: Service هو البرنامج اللي شغال، Port هو المكان اللي بيسمع فيه. المحاضر قال: "كل Service شغال على Port، والـ Port بيتعرف من الـ Protocol".
- **Compensating control**: بديل مؤقت لما الحل الأساسي مش ممكن يتطبق.

---

## 2.7 — Non-console Administrative Access (الدخول الإداري غير الـ Console)

### المحاضر قال
- **Console** = كابل مباشر بين اللابتوب والجهاز (Back-to-back). ده **مش شبكة**.
- **Non-console** = الدخول عن طريق الشبكة (Telnet، SSH، RDP، HTTP).
- المحاضر قال: "الـ Non-console لازم يكون مشفر". Telnet و HTTP **ممنوعين**، و SSH و HTTPS مسموحين.
- المحاضر قال: "على Linux: SSH v2 أو أعلى. على Windows: TLS 1.2 أو أعلى". ⚠ ده تفسير المحاضر؛ الـ TLS version متفصّل في Requirement 4.2.1.
- المحاضر ذكر: "الـ Wi-Fi Access Point ممكن يكون عنده WEP أو WPA، والـ admin password لازم يتغير من الـ default (admin/admin)".

### معناه بالظبط
- ✅ **2.2.7**: "All non-console administrative access is encrypted using strong cryptography."
- **SSH (Secure Shell)**: دخول آمن على الـ Linux/Unix. ✅ بيتعمل بـ SSH v2.
- **RDP**: دخول سطح المكتب عن بعد على Windows. ⚠ لازم يتشفر بـ TLS.
- **Strong cryptography**: تشفير معتمد زي AES و TLS 1.2+.

---

## 2.8 — Wireless (الـ Wi-Fi)

### المحاضر قال
- لو الـ Wireless متوصل بالـ CDE أو بينقل داتا حسابات، لازم **Vendor defaults تتغير** (زي كلمة السر الافتراضية) عند الـ Installation.
- المحاضر قال: "الـ Encryption keys" بتاعة الـ Wireless لازم تتغير لما **أي حد** عنده معرفة بيها يخرج من الشركة.

### معناه بالظبط
- ✅ **2.3.1**: "For wireless environments connected to the CDE or transmitting account data, all wireless vendor defaults are changed at installation or are confirmed to be secure."
- ✅ **2.3.2**: "For wireless environments connected to the CDE or transmitting account data, wireless encryption keys are changed as follows: whenever personnel with knowledge of the key leave the company or change roles، whenever a key is suspected or known to be compromised."

---

## 2.9 — Primary Function و Unique UID 0 (من تسجيل CIS_Benchmarks)

### المحاضر قال
- على Linux/Unix: **UID 0** = الـ Root. المحاضر قال: "لازم الـ Root هو الوحيد اللي عنده UID 0".
- الفكرة: أي حساب تاني عنده UID 0 = مالوش لازمة، لأنه بيكون Root بالقوة.
- ⚠ أمر التحقق (`awk -F: '($3 == 0) {print $1}' /etc/passwd`) من معرفة عامة، مش من التسجيل.

### معناه بالظبط
- **UID (User ID)**: رقم بيحدد المستخدم على Linux. الـ UID 0 = Root (صلاحيات كاملة).
- ✅ ده متفق مع 2.2.x (Default/Unnecessary accounts) و 8.2.x (Unique IDs).

---

## 2.10 — Remote Access، MFA، والـ Service Accounts  [من تسجيل RemoteMFA]

### المحاضر قال
- **MFA للـ Remote access من برا الـ Entity**: لازم يكون فيه **2 MFA**:
  1. أول MFA على الـ VPN (الدخول للشبكة).
  2. تاني MFA على السيستم نفسه (الدخول للـ CDE).
- لو المستخدم في الشركة (مش Remote)، مش محتاج MFA على الـ VPN؛ ده للـ Remote بس.
- المحاضر قال: الـ MFA System نفسه لازم يتأمن، لأن ممكن المهاجم يحاول يعمل Replay للـ OTP، أو يكسر الـ MFA بطريقة أخرى.
- **الـ Factors** لازم تكون 2 مختلفين: باسورد + OTP، أو باسورد + بصمة.

### Service Accounts والـ Interactive Accounts
- المحاضر شرح: **Service account** = حساب بيتكلم بيه سيستم مع سيستم (زي Application ↔ Database) من غير إنسان.
- **Interactive account** = حساب بيستخدمه إنسان.
- المحاضر قال إن الـ **Interactive account** لازم:
  - **Prevented** إلا في ظروف استثنائية (Exceptional circumstances).
  - **Limited to the time needed** (لمدة محدودة بس).
  - **Business justification** موثق.
  - **Explicit approval** من الإدارة.
  - **Individual user identity confirmed** قبل ما يتعطى الـ access.
  - **Every action attributable** للمستخدم الفردي.
- المحاضر قال: "الـ Session بتاع الـ Interactive account لازم يتسجل بـ Screen recording" ⚠ ده تفسير المحاضر، المعيار بيطلب الـ Attribution مش الـ video.
- **الـ Password في الكود**: ممنوع يكون Hard-coded، وممنوع يبقى موجود في الـ Debug logs.

### معناه بالظبط
- ✅ **8.4.2 / 8.4.3**: MFA لكل Non-console access للـ CDE، ولكل Remote access من برا الـ Entity.
- ✅ **8.2.2 / 8.6.1 / 8.6.2 / 8.6.3**: حسابات الـ Interactive و Service والـ Application ليها شروط محددة.
- **Replay attack**: المهاجم يسجل الـ OTP ويعيد استخدامه.
- **Hard-coded password**: الباسورد مكتوب جوه الكود.

---

## 2.11 — Auditor و الـ Assessment (من تسجيل Auditor_Req2)

### المحاضر قال
- الـ Auditor (المقيّم) لازم يعرف **الـ Requirement كويس**، عشان يعرف الـ Evidence المطلوب.
- المحاضر شرح إن الـ **Assessor** بيعمل 3 حاجات:
  1. **Interview** (مقابلة الشخص المسؤول).
  2. **Document review** (مراجعة الـ Network diagram والـ Policy).
  3. **Observe** (ملاحظة الـ Config على الـ System).
- المحاضر قال: "الـ Assessor بيكتب ROC (تقرير) بناءً على الحاجات دي".
- المحاضر قال إن الـ **Sample** بيتاخد حسب الـ Risk، مش كل الأجهزة.
- المحاضر قال إن الـ **QSA** بيتكلم مع الـ Team Lead، وبيعمل Sign-off ⚠ (تفاصيل التوقيع في Requirement 12 وS-AOC).

### معناه بالظبط
- **ROC (Report on Compliance)**: التقرير الكامل بتاع الـ QSA.
- **QSA (Qualified Security Assessor)**: معتمد من PCI SSC بيعمل الـ Assessment.
- **Sample**: عينة من الأجهزة بتتفحص بدل كلها.
- **Evidence**: الدليل (Screenshot، Config file، Email، Log).

---

## 2.12 — Denial of Service (DoS) و Ping (من تسجيل DoS_ConfigReview)

### المحاضر قال
- الـ **Ping (ICMP)** ممكن يتستخدم في هجوم **DoS** (Denial of Service).
- المحاضر قال: الـ Service المفتوح على الـ Public IP محتاج تبرير، أما الـ Internal connection من Server للـ Firewall فممكن يكون مقبول لأنه محمي بـ IPS/IDS.
- المحاضر قال إن **Any-to-Any rule** ("any source any destination any port any service") = كارثة، لأنها بتفتح كل حاجة.
- المحاضر قال: **Configuration Review** للـ Firewall لازم يتعمل كل **6 شهور** (1.2.7).
- المحاضر ذكر **Golden Image** (صورة الجهاز الأساسية المعتمدة) كـ baseline.
- المحاضر قال: "مش بتفحص كل الـ Firewall، بتاخد Sample".

### معناه بالظبط
- **DoS (Denial of Service)**: هجوم بيغرق الـ Service بطلبات لحد ما يقع.
- **ICMP**: البروتوكول اللي الـ Ping بيستخدمه.
- **Golden Image**: نسخة مرجعية نظيفة من الجهاز بتتستخدم للنسخ.

---

## 2.13 — الـ Remote Access عن طريق Jump Server (ملاحظة)
- المحاضر ذكر إن الدخول عن طريق **Jump server** (Bastion host) بيقلل المخاطر، لأن الموظف بيدخل على الـ Jump أولاً، ومنه للـ CDE.
- ✅ ده مرتبط بـ 1.5.1 و 8.4.2.

---

## 2.14 — ملخص الـ Requirement 2 (المراجعة)

| الموضوع | المطلوب | المعيار (✅) |
|---|---|---|
| Configuration Standard | مكتوب، يغطي كل الأجهزة، متوافق مع CIS أو Vendor | 2.2.1 |
| Primary Function | وظيفة واحدة لكل جهاز | 2.2.3 |
| Default Accounts | تتغير أو تتعطل | 2.2.2 |
| Unnecessary Services | تتعطل | 2.2.4 |
| Insecure Services | Justification + ميزات أمان إضافية | 2.2.5 |
| Security Parameters | مضبوطة لتمنع الإساءة | 2.2.6 |
| Non-console Admin Access | مشفّر (SSH/TLS) | 2.2.7 |
| Wireless Defaults | تتغير | 2.3.1 |
| Wireless Keys | تتغير عند خروج أي شخص عنده معرفة | 2.3.2 |

---

> **الخطوة الجاية:** Requirement 3 (تخزين الداتا والتشفير والـ Keys) — وهو أطول Requirement في التسجيلات.
