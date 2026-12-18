# R02 — Requirement 2: إعدادات آمنة لكل مكونات الـ System (Hardening)

> ⚠ = محتاج تأكيد أو التفريغ فيه غلط محتمل. ✅ = متراجع في نص PCI DSS v4.0.1.
> المصادر: Req2_Complete، Hardening_Audit، InsecureServices، CIS_Benchmarks_PrimaryFunction_UID0، Cisco_DefaultAccounts_Banner_Windows_Checks، DoS_ConfigReview، RemoteMFA_MFAHardening_ServiceAccounts، Auditor_Req2 (7 تسجيلات).

## 2.1 — السياسات والإجراءات
- ✅ Requirement 2 زي أي Requirement تاني: لازم يكون ليه **Policy و Procedures** مكتوبين ومحدثين ومعروفين (زي ما اتشرح في Req 1.1.1).
- المحاضر قال: الـ Requirement 2 مش بس "Hardening" — هو كمان **Inventory** لكل الـ Components و**Ownership** لكل واحد.

## 2.2 — Configuration Standards (الهاردنج ستاندرد)

### ✅ 2.2.1 — Configuration Standards
لازم تكون:
- **Covers all system components** (تغطي كل الـ Components).
- **Addresses all known vulnerabilities** (تعالج كل الـ Vulnerabilities المعروفة).
- **Consistent with industry-accepted hardening standards** (زي CIS Benchmarks أو توصيات الـ Vendor).
- **Updated** كل ما يظهر Vulnerability جديدة (حسب Requirement 6.3.1).
- **Applied** لما ييجي System جديد، و**verified** إنه اتطبق قبل أو فوراً بعد ما يتوصل بالـ Production.

**المحاضر شرح الـ Hardening Standard:**
- يعني الهاردنج ستاندرد هو **Checklist** بيقول إيه اللي يتعمل على كل Component عشان يتأمن (Remove unnecessary services، Change defaults، Enable logging، إلخ).
- الـ Standard ممكن يكون: **CIS Benchmarks** (الأشهر، وفيه ستاندرد لكل نظام: Windows، Linux، AIX، HP-UX، Cisco)، أو **Vendor Best Practices** (من الشركة المصنعة).
- المحاضر قال: الـ CIS "بيغطي تقريباً كل الأنظمة"، وده الـ Reference الأشهر في الـ Assessment.
- ⚠ المحاضر قال إن البي سي اي بتذكر CIS كـ "هاردنج 100%" — ده مش دقيق؛ المعيار بيقول "industry-accepted" وCIS واحد منهم بس.

### ✅ 2.2.3 — Primary Function (وظيفة أساسية واحدة لكل Component)
- ✅ (من تسجيل CIS_Benchmarks) المحاضر قال: **Primary Function اللي بتحتاج Security Levels مختلفة** لازم تتعالج لكل واحدة لوحدها: **Only one primary function exists on a system component**.
- مثال: سيرفر عليه Operating System + Application + Database → **مش مقبول**.
- الفكرة: لو السيرفر وقع، وقعت وظيفة واحدة بس، ومش هتاخد معاها الباقي.
- المحاضر قال: "عشان لو حاجة وقعت، هي لازم تبقى One Primary Function".
- ✅ ده نص Requirement 2.2.3: Only one primary function exists on a system component (وده اللي المحاضر سماه Primary Function).

### 2.2.2 — Vendor Default Accounts (الحسابات الافتراضية)
- ✅ الـ Default Accounts اللي بتيجي مع الـ System (زي admin/admin أو root/password) **لازم تتغير أو تتعطل**.
- المحاضر شرح: لو هتستخدم الـ Default Account، لازم تغيّر الـ Password. لو مش هتستخدمه، لازم تحذفه أو تعمله **Disable**.
- مثال عملي: Routers وSwitches (Cisco) بيجيلهم Default user اسمه "admin" بباسورد معروف → لازم يتغير اسمه ويتغير الباسورد.
- SNMP: الـ Community String الافتراضي (public/private) لازم يتغير. SNMP v1/v2 غير آمنين؛ الـ v3 هو المطلوب.
- المحاضر قال: لازم يتعمل **Renaming** للـ Default User، وده موجود في الـ Requirement 2 بالـ v2.1 (في الـ Version القديمة).

### ⚠ الـ Warning Banner (مش مربوط برقم معين في الـ PDF — محتاج تأكيد)
- (من تسجيل Cisco) الـ Banner مطلوب: Warning Banner عند الـ Login، فيه كلام زي: "This device belongs to Bank XYZ. Only authorized people have access..." عشان لو حصل تحقيق ما يقولش "أنا ما كنتش أعرف".
- المحاضر قال: الـ Banner ده بيحمي من **Non-repudiation** (عدم الإنكار).
- ⚠ المحاضر قال كمان إن الـ Cisco بيتعامل مع **Password Policy** عن طريق **Cisco ISE / TACACS+ ⚠ (التفريغ مش واضح)**.

### 2.2.4 — Only Necessary Services (الخدمات الضرورية بس)
- ✅ Only necessary services, protocols, daemons, and functions are enabled, and all unnecessary functionality is removed or disabled.
- المحاضر شرح: على Windows ممكن يكون فيه خدمات زي **Telnet / FTP / SNMP / Themes** (Theme service دي بتتغير ثيمات الويندوز، وفيها Vulnerability معروفة ⚠).
- كل الـ Services بتشتغل على **Ports** معينة. الـ Services دي بتتعرف من Lists (زي Insecure Services List من Microsoft/Linux).
- المحاضر قال: لو عايز تعرف الـ Insecure Services، ممكن تسأل ChatGPT أو تراجع الـ CIS؛ ⚠ (المحاضر بيقول كده بشكل عام).

### 2.2.5 — Insecure Services (الخدمات غير الآمنة)
- ✅ لو فيه Insecure Service (زي Telnet أو FTP أو SNMP v1/2) ومحتاجه لـ Business Need:
  1. **Business Justification** لازم تتوثق.
  2. **Additional Security Features** لازم تتوثق وتتطبق عشان تقلل الـ Risk (زي تحديد IP Sources، أو IPSec، أو Firewall rule).
- المحاضر قال: "مش documented بس؛ لازم يكون فيه Justification": يعني لازم تكتب **ليه** الـ Service دي مفتوحة وبتخدم إيه، مش بس "مفتوحة".
- مثال: Windows Server اتطبقت عليه Expiry، ومش قادر تغيره دلوقتي → بتحطه **ورا Firewall** لا يوصل له النت ولا هو يوصل للنت، أو تخلي له Access List ضيقة. ده **Compensating Control** (بديل مؤقت).

### ✅ 2.2.6 — System Security Parameters (تهيئة Parameters تمنع إساءة الاستخدام)
- ✅ System security parameters are configured to prevent misuse.
- المحاضر قال: الـ System Parameter لازم تتكون صح عشان تمنع الـ Malicious Activity (الـ Hardening Standard بيشرح تفاصيلها).
- المحاضر شرح: ممكن يكون عندك Ping Service، وفي مرة تعتبره Secure ومرة تعتبره Justified حسب الـ Security Layers اللي حاطها على نفس الـ Rule.

### 2.2.7 — Non-console Administrative Access (الوصول الإداري غير الـ Console)
- ✅ All non-console administrative access is encrypted using strong cryptography.
- المحاضر شرح "Console" و "Non-console":
  - **Console** = كابل مباشر (Serial/Console Cable) بين اللابتوب والجهاز (Back-to-back). ده مش شبكة.
  - **Non-console** = وصول من الشبكة: Telnet، SSH، HTTP، RDP، إلخ.
- **الـ Non-console لازم يبقى مشفر**: Telnet و HTTP **ممنوعين**، SSH و HTTPS مسموحين.
- ⚠ المحاضر قال: "SSH v2 أو أعلى" على لينكس، و"TLS 1.2 أو أعلى" على ويندوز. ده قول المحاضر ومحتاج تأكيد بالـ PCI DSS Requirement 4.2.1 (TLS version).

### ✅ 2.3.1 — Wireless Vendor Defaults
- ✅ لو الـ Wireless متصل بالـ CDE أو بينقل Account Data: الـ Vendor Defaults لازم تتغير عند الـ Installation، أو تتأكد إنها آمنة (زي ما المحاضر قال: "الدافولت كونفيجريشن لازم تتغير").

### ✅ 2.3.2 — Wireless Encryption Keys
- ✅ الـ Keys بتاعت الـ Wireless بتتغير لما أي شخص عنده معرفة بيها يخرج من الشركة (المحاضر قال: "لما اللي ماسك الكي يمشي")، ولو الـ Key اتكشف بأي طريقة.
- ⚠ المحاضر قال كمان: الـ WPA/WPA2 في الـ Wireless ممكن يتكسر بالـ Wi-Fi Cracking، والـ Admin Password بتاع الـ Access Point لازم يتغير من الـ Default (admin/admin).

### 2.3 — Wireless (ملاحظات إضافية)
- المحاضر ذكر إن الـ Wireless الـ Default Password أو الـ SNMP Community ممكن يبقى Default.
- ⚠ ده مرتبط بـ R02.2.2 (Default accounts) و R04.2.1.1 (Wireless encryption) — محتاج الـ PDF للتأكد.

## 2.4 — Inventory و Ownership (المحاضر قال)
- الـ Inventory لازم يكون فيه كل الـ System Components، ومين المسؤول عن كل واحد (Owner).
- المحاضر قال: مش بس الـ Server؛ كل الـ Network Devices (Switches، Routers، Firewalls، WAF) لازم تتسجل.
- ⚠ محتاجة تأكيد في 2.4 أو 2.5 (ومعايير الـ Inventory في Requirement 2.4.1).

## 2.5 — Hardening Standard Maintenance (الصيانة الدورية)
- المحاضر قال: الـ Hardening Document لازم يتراجع ويتحدث مع كل Update للـ Vendor أو الـ Vulnerability الجديدة (زي Zero Day).
- ⚠ الـ Update بيتعمل كل **Change Management** (Requirement 6.5.1).

## 2.6 — Hardening Standard Compliance (الالتزام)
- المحاضر قال: **الـ Hardening Standard لازم يكون Consistent مع الـ Industry Standard**، ومش تكتب حاجة من دماغك.
- لو عندك Linux وعايز تطبق Windows Hardening → **غلط** (مش Compliant مع الـ Industry).
- ⚠ الجزء ده المحاضر كرره كتير، والتفريغ فيه تكرار كتير.

## 2.7 — Zero-Day و Vulnerability Management (التحديث)
- المحاضر شرح: **Zero-Day** = Vulnerability جديدة طلعت النهارده، والـ Vendor لسه ماعملش لها Patch.
- ✅ الـ Hardening Standard لازم يتحدث كل ما يظهر Vulnerability (2.2.1).
- ✅ الـ Systems اللي اتطبق عليها Hardening قبل كده لازم **يتعمل لها Patch/Update** بالـ Hardening الجديد.

## 2.8 — Change Management و Hardening
- المحاضر قال: لو هتعمل **Minor Change** على الـ Hardening، ممكن ما تعملش له Change Request؛ لو **Major Change** لازم يتعمل CR.
- ⚠ ده Requirement 6.5.1، محتاج تأكيد.

## 2.9 — Multi-Factor و Remote Access (من تسجيل RemoteMFA)
- ✅ (Requirement 8.4.2 و8.4.3) MFA لازم يتعمل:
  - **لكل Remote Access من برا الـ Entity** (زي الـ VPN): MFA اتنين: مرة على الـ VPN ومرة على الـ System (مثلاً Login للـ CDE).
  - ⚠ المحاضر قال: **2 layers of MFA**: الأولى على الـ VPN، والتانية على السيستم.
- المحاضر شرح إزاي الـ MFA يتحمى: الـ OTP لازم يتحمي من Replay Attacks (مش يبقى قابل لإعادة الاستخدام). ومايتعطلش على اليوزر (Bypass) ده ممنوع.
- **MFA Factors**: لازم 2 Factors مختلفين (زي باسورد + OTP، أو Biometric + Password).
- ✅ الـ MFA Admin مسؤوليته الـ IT.

## 2.10 — Interactive vs Service (Service Accounts)  [من RemoteMFA]
- **Service Account (Non-interactive)**: حساب بيتكلم مع Systems تانية (زي Database-to-Database) من غير أي Human. ما بيتعملهوش Login interactive.
- **Interactive Account**: حساب بيستخدمه إنسان.
- ✅ (Requirement 8.6.1-8.6.3) الـ Interactive Account:
  - **Prevented** إلا لو محتاجه في **Exceptional circumstances** (ظروف استثنائية).
  - **Limited to the time needed** للـ Operation بس.
  - **Business justification** لازم يتوثق.
  - **Explicit approval من الـ Management**.
  - **Individual user identity confirmed** قبل ما يتعطى الـ Access.
  - **Every action attributable to individual user**: كل حركة بتتعمل لازم تتسجل باسم الشخص اللي عمل الـ Action.
- المحاضر قال: الـ Session بتاع الـ Interactive Account لازم يتسجل بـ Screen Recording (فيديو) ⚠ (ده مش شرط في المعيار، ده المحاضر بيقول).
- ⚠ **Password في الـ Code**: الـ Username والـ Password مش لازم يبقوا Hardcoded في الـ Application (Requirement 8.6.2).
- ⚠ **Debug Logs**: الـ Logs (Debug/Error) لازم ما تحتويش Passwords أو Usernames (Requirement 8.6.3 ⚠).

## 2.11 — Primary Function وأنواع الـ Systems
- Only one primary function per system (2.2.3).
- المحاضر ذكر: الـ Active Directory على سيرفر، والـ Application على سيرفر تاني، والـ Database على سيرفر تالت.

## 2.12 — Insecure Protocols و Default Accounts (Cisco و Windows)  [من Cisco_DefaultAccounts]
- **Cisco Switches**: Default User اسمه admin، ولازم يتغير.
- **Cisco ISE / TACACS+**: بيتعمل له **Password Policy** مركزي (ممكن ⚠).
- **Windows**: Audit Trail عن طريق:
  - `MMC` أو `secpol.msc` أو `gpedit.msc`.
  - `audit.msc` يتراجع فيه الـ Audit Policy.
  - Windows Update history (Installed patches) من Control Panel → Windows Update.
- **NTP (Time Sync)**: الـ Time Server لازم يتعرف (W32tm /query/status أو Registry: HKLM\SYSTEM\CurrentControlSet\Services\W32Time\Parameters).
- **Windows Patch Level**: لازم يتعرف آخر Patch اتركب إمتى (Requirement 6.3.3).
- المحاضر قال: **الـ Auditor ما يقدرش يشوف الـ Windows بدون معرفة**، ولازم يكون عنده Skills (Auditor Competency).

## 2.13 — Auditor و Team Dynamics  [من Auditor_Req2 والتسجيلات]
- المحاضر شرح إن الـ Auditor بيسأل أسئلة، ولازم يعرف يعمل **Interview** مع الـ Admin، ويشوف **Evidence** (Screenshot، Config Files، Logs)، ويعمل **Sample** (عينة).
- الـ Auditor بيكتب الـ Report بناءً على الـ Interview والـ Document Review والـ Observation (الـ 3 أنواع).
- ✅ الـ Auditor لازم يعرف الـ Requirement كويس عشان يعرف الـ Evidence المطلوب.
- المحاضر قال: "الـ Systems Administrator بيعرف أكتر منك"، فالـ Auditor لازم يكون عنده فهم مش مجرد قراءة للـ Checklist.
- ⚠ المحاضر قال: الـ QSA "بيتكلم مع الـ Team Lead" و"بيعمل Sign-off" ومحتاج تأكيد.

## 2.14 — الـ Oracle DBA وقاعدة البيانات (من Cisco_DefaultAccounts)
- المحاضر قال: لو هتراجع الـ Oracle DB، لازم تعرف الـ Version: `SELECT * FROM v$version` (ممكن تختلف ⚠).
- ⚠ مش متأكد من الاسم الصحيح للـ View.

## 2.15 — Denial of Service و Ping (من DoS_ConfigReview)
- المحاضر شرح إن الـ Ping (ICMP) ممكن يتعمل بيه **DoS**. الـ Ping بيتسمح بيه في بعض الأماكن ومش في غيرها.
- ✅ الـ Services المفتوحة على الـ Public IP لازم تتراجع (Requirement 1.2.5 و2.2.4).
- الـ Internal Connection (من Server لـ Firewall) ممكن يتعمل له Justification، لأن الـ Internal بيتحمي بـ IPS/IDS.
- **Any/Any Rule**: المحاضر شرح إن الرول اللي فيها `any source any destination any port any service` **معناها كارثة** (Deny Default مش موجود).
- ✅ Configuration Review بتاع الـ Firewall كل 6 شهور (Requirement 1.2.7).
- المحاضر قال: الـ Golden Image (صورة الجهاز الأساسية) ممكن تستخدم كـ Baseline.
- **Sampling**: مش بتفتح كل الـ Firewalls؛ بتاخد Sample. الـ Sample بيختلف حسب الـ Risk.

## 2.16 — Insecure Services (Windows Services)  [من InsecureServices]
- Windows بيفتح Services زي Remote Registry، Print Spooler، SMB v1، وغيرها ⚠ (التفريغ قليل).
- ✅ كل Service لازم تتراجع: هل Necessary؟ هل Secure؟ هل Justified؟

## 2.17 — الخلاصة (مراجعة سريعة)
1. Hardening Standard (CIS أو Vendor) لكل Component، ومتحدث.
2. Default Accounts اتغيرت أو اتعطلت.
3. Only necessary services. Insecure services لازم Justification + Extra controls.
4. Non-console admin access مشفر (SSH، HTTPS، TLS 1.2+).
5. Primary function واحدة لكل System.
6. Interactive accounts محكومة: Approval، Time limit، Attribution.
7. MFA على Remote Access (اتنين Factors).
8. Warning Banner على الأجهزة.
