# S — Scoping والـ Assessment (كل التسجيلات المتعلقة بتحديد الـ Scope)

> الرموز: ⚠ = محتاج تأكيد أو التفريغ فيه غلط محتمل. التفريغ الأصلي بيتكلم عامية مختلطة بإنجليزي؛ الملخص ده بيرتبه ويحافظ على كل نقطة.

## S1 — تتبع الملفات لكل Process (Tracing All Files per Process)  [PCI_Recording_Tracing_Files_MIS_Segmentation_Subnets]

### الفكرة
- لازم تعمل **Tracing** لكل الملفات (Data Files) الخاصة بكل Process، من أول نقطة لحد آخر نقطة.
- المحاضر قال: مش مطلوب تعمله من أول يوم، بس لازم توصل لها. الوصول ليها بيجي لما تفهم **إزاي البزنس بيمشي**.
- الهدف: تعرف **فين الداتا** عشان تقدر تطبق الكنترولز عليها، وتعرف إيه اللي في الـ Scope وإيه اللي برا.

### Outsourced Card Manufacturing (تصنيع الكروت خارجياً)
- مثال شركة فاليو (Valu): بتعمل Mobile App → العميل بيطلب كارت → الطلب بيروح لـ **Processor (مثلاً Modern/Mod Pay ⚠)** → بيدخل داتا العميل (الاسم، تاريخ الميلاد، إلخ) على **Card Management System (CMS)** عند الـ Processor → بيطلع **Embossing File** → المصنع (عند الـ Processor) بيطبع الكارت → بيتبعت للعميل بالكورير.
- العميل بيعمل **Activation** من تطبيق فاليو، ويغير الـ PIN، ويبدأ يستخدم الكارت.
- المحاضر قال: نفس النموذج ممكن يكون عند بنك زي بنك مصر، وبيوضح إن نص السيستمز عند البنك والباقي (ربعها عند البنك وتلات أرباعها جزء في PCI وجزء في Non-PCI ⚠).
- **Fintech vs Bank**: الـ Fintech والبنوك الاتنين بيتعاملوا مع الكروت؛ الـ Fintech ممكن يبقى Outsourced.
- البنك ممكن يبقى عنده العملية **in-house** أو **outsourced** (Out-sourced مع Processor).

### الفكرة الأساسية للـ Scope
- المحاضر قال: "الهدف إن احنا نحط الكونسبت كويس":
  1. حدد السيستمز اللي في الـ Scope.
  2. اعمل Audit واعرف الملفات فين.
  3. اعرف الـ Flow.
  4. اعرف المطلوب تطبق عليها من الكنترولز عشان تأمن الداتا؛ لو مش عارف مكان الداتا مش هتقدر تأمنها.
- "متستصعبوش المنظر": Diagram كبير بيتعمل ويتقسم.

### ملاحظة الـ Flow
- Component (سيستم) → Process → Stores/Process/Transmits Card Data.
- الـ Scope بيتكتب في Section اسمها **Scoping Section** في التقرير، مع Description تفصيلي للبيزنس بروسيس.
- المحاضر قال: "انت فهمت البيزنس بروسيس بيمشي إزاي، تقدر تشرحه بالتفصيل في الـ Report".

### MIS (Management Information System)
- سيستم شهير في كل البنوك، بيجمع الداتا من كل الأنظمة (Cards، Swift، Treasury، إلخ)، وبيطلع منه **تقارير المجلس (Board Reports)** والـ Financial Statements.
- ⚠ المحاضر قال MIS "اسم تكنولوجي" ومش سيستم واحد: في Data Warehouse كتير. وذكر إن فيه MIS بيتعمل على Oracle Fusion، واسم تاني غير واضح في التفريغ (ويندو ⚠).
- **المشكلة:** MIS بياخد داتا فيها PAN (كارد) ومن هنا بيبقى **CDE** (Store Card Data)، أو على الأقل **Connected-To** حسب حالته.

### Trading / Treasury Systems
- بنوك بتتاجر بالعملات والأسهم (Trading)، عندها **Treasury Systems**.
- ⚠ المحاضر ذكر اسم Trading System (Condor Plus ⚠) وده مش متأكد منه.
- الفكرة: الـ Treasury Systems مش دايماً في الـ CDE، لكن لو بتشارك في الـ Network أو بتخزن داتا كارت → بتدخل الـ Scope.

### Data Warehouse و Executive Reports
- Data Warehouse بياخد داتا من كل الأنظمة، فلازم يتحدد: هل فيه PAN؟ لو فيه → CDE.
- Executive Reports (تقارير الإدارة العليا) بتطلع من MIS أو Data Warehouse. لو التقرير فيه PAN → الـ Report نفسه داتا كارت.

### دوائر الـ Scope (3 دوائر)
- **CDE**: فيه Card Data (Store/Process/Transmit).
- **Connected-To (Non-CDE)**: متصل بالـ CDE بس مش فيه داتا كارت.
- **Out-of-Scope**: مفيش أي اتصال بالـ CDE.
- المحاضر شرح: لو سيرفر عليه CD وسيرفر تاني على نفس الـ Subnet من غير أي Isolation → **الاتنين CDE**.
- **الحل:** Isolation بين السيرفرين. المحاضر سأل السؤال: إزاي نعمل Isolation بين سيرفرين في نفس الـ Network Segment؟ الإجابة: **Jump Server** (ومعاه Firewall)، أو ⚠ Subnet مختلفة (/24)، أو Firewall بين الـ Segments.

### Network Segmentation (Subnets /24 و Firewall و Jump Server)
- مثال عملي: CDE على Subnet 10.10.10.0/24 وسيرفر تاني 10.10.11.0/24.
- المحاضر قال: "/24" = 254 IP (من 1 لـ 254).
- لو السيرفرين في **نفس الـ /24** → مفيش Segmentation بالـ IP وحده، لازم Firewall أو VLAN.
- الفكرة: **الـ Subnet مش كفاية لوحده؛ لازم Firewall/ACL يمنع الاتصال**. وده اللي بيخلي حد يبقى Out-of-Scope.

### الخلاصة
- Tracing = تتبع كل ملف وكل Process من أول إدخال الداتا لحد التخزين والتقارير.
- Scope = كل سيستم بيشتغل على داتا كارت أو متصل بيها بدون Isolation.
- Isolation = Firewall/ACL/Jump Server/Subnet (لازم يتثبت بالـ Segmentation Test).

---


## S2 — الـ AOC والـ QSA/ISA و الـ Evidence  [PCI_Recording_AOC_QSA_ISA_Lead_Dates_Evidence_Remote_Assessment، PCI_Recording_AOC_Signing_Dates_Compliance_Status_QA_Signature_Closing]
- ✅ **AOC (Attestation of Compliance)**: الوثيقة الرسمية اللي بتثبت إن الـ Entity Compliant؛ بتتوقع من الـ Entity والـ QSA.
- ✅ **QSA (Qualified Security Assessor)**: شركة معتمدة من PCI SSC بتعمل الـ Assessment (ROC).
- ✅ **ISA (Internal Security Assessor)**: موظف داخل البنك (Internal) متدرب ومعتمد من PCI SSC عشان يعمل Self-assessment أو يساعد الـ QSA. ⚠ المحاضر قال إن الـ ISA ماينفعش يعمل الـ ROC بمفرده.
- ✅ **Contact Details**: الـ AOC بيتكتب فيه: اسم الـ Contact، التايتل، رقم الموبايل، الإيميل.
- ✅ **Lead QSA / QA Reviewer**: لازم يكون فيه **Quality Assurance** (QA) مستقل عن الـ Assessor بيراجع الـ Report.
- ✅ **Dates**: لازم يتحدد تاريخ الـ ROC وتاريخ الـ Evidence الأخير (Evidence cut-off). الـ Report ما يطلعش قبل آخر Evidence.
- ✅ **Compliance Status** في الـ AOC: Compliant / Non-Compliant / Not Applicable — ولازم يتختار واحد بس.
- ✅ **Signatures**: التوقيعات (الـ Entity، الـ QSA، الـ Lead QSA) بتكون بتواريخ متطابقة؛ لو فيه اختلاف بين الـ Dates ممكن تبقى Finding.
- المحاضر قال: "الـ Remediation بعد الـ Scan": لو فيه Finding اتعمله Fix، لازم يتراجع وتتعمله Retest قبل الـ AOC.
- ✅ **Evidence Collection**: تاخد كل الـ Evidence (Policies، Network Diagram، Screenshots، Logs، Scans) قبل الـ Cut-off، ومش بعده.
- المحاضر قال: "لو فيه Pentest أو Scan لسه شغال، توقفه وتقفل الـ Evidence، ما تستناش".
- ✅ **Remote Assessment**: الـ QSA ممكن يعمل الـ Assessment عن بُعد (Video Call/Remote Access) بشروط: الـ Evidence يتشارك بطريقة آمنة، والـ Screen sharing ممكن يعرض Card Data لو مش معمول له Masking.
- ✅ **Evidence Naming**: لازم يكون فيه Naming Convention واضح للـ Evidence files.
- ✅ **Interview References**: كل Interview لازم يتوثق (مين اتقابل، إمتى، إيه اللي اتقال).

## S3 — Compensating Control Worksheet و AOC Part 2  [PCI_Recording_Compensating_Control_Worksheet_AOC_Part2_Services_Locations_Confidentiality، PCI_Recording_Conflict_Interest_Consulting_Subcontracting_Evidence_Retention، PCI_Recording_Consecutive_Years_Rotation_Full_Partial_Scope_Exclusion]
- ✅ **Compensating Control Worksheet (CCW)**: لازم يتعمل لكل Requirement فيه Compensating Control، ويشمل: الـ Constraint (ليه مش بنقدر نطبق المعيار)، الـ Objective، الـ Risk، الـ Compensating Control، وتقييم فعاليته.
- ✅ **AOC Part 2 (Services Locations)**: قايمة بالـ Services والـ Locations اللي في الـ Scope.
- ✅ **Confidentiality**: الـ QSA ملزم بـ NDA، والـ Client Data ما يتشاركش برا الـ Engagement.
- ✅ **Conflict of Interest**: الـ QSA ممنوع يعمل Assessment لنفس العميل اللي عمل له Consulting (في نفس السنة)؛ ده متوقع في الـ QSA Qualification.
- ✅ **Subcontracting**: الـ QSA ممكن يستخدم Subcontractor، بس لازم يتذكر في الـ Report.
- ✅ **Evidence Retention**: الـ Evidence بيتحفظ **3 سنين** (⚠ محتاج تأكيد من QSA Program Guide).
- ✅ **Rotation (Consecutive Years)**: الـ QSA ممكن يتغير كل كام سنة (⚠ المحاضر قال كل 3 سنين).
- ✅ **Full vs Partial Scope**: الـ Assessment ممكن يتعمل كامل (Full Scope) أو جزئي حسب الـ Scope (Partial Scope Exclusion).

## S4 — هيكل الـ ROC و الـ Assessment Introduction  [PCI_Recording_Assessment_Intro_Scoping_Segmentation_Team_Timeline]
- ✅ **ROC Template** (Report on Compliance): تمبلت رسمي من PCI SSC **مش بيتغير**؛ كل الـ QSA لازم يستخدموه.
- ✅ **Section 1 — Introduction**: بيانات الـ Organization (الاسم، العنوان، الـ Business، الـ Contact)، والـ Assessor، والـ Products (انواع الـ Systems والـ Cards).
- ✅ **Section 2 — Business Overview**: شرح البزنس (البنك ايه، بيقدم ايه) والـ Card Processes.
- ✅ **Section 3 — Scoping**: شرح الـ Scope (CDE، Connected، Out-of-scope)، والـ Data Flow، والـ Network Diagram، والـ Systems، والـ Third-parties.
- ✅ **Timeline**: الـ Assessment بياخد **5 أيام** للبنك الصغير، و**7 أيام** للبنك الكبير (المحاضر قال كده).
- ✅ **Interview Plan**: لازم تحدد مين هتقابل (Network، DBA، Security، Application، Card Ops)، وتتابع الـ Interview بالـ Checklist.
- ✅ **Business Understanding**: الـ QSA لازم يفهم البزنس قبل ما يبدأ الـ Technical (زي R01 — "فهم البيزنس الأول").
- المحاضر قال: "الـ Network Diagram والـ Data Flow Diagram" لازم يبقوا جزء من الـ Evidence.
- المحاضر شرح **Assessment Principles** (من التسجيل الثاني): الـ QSA لازم يغطي **كل الـ Controls** للـ Systems اللي في الـ Scope، مش عينة بس، ومينفعش يرجع للعميل كل شوية عشان يسأل — **Cover everything in one visit**.

## S5 — Sampling و الـ Self-Preparation و Principles  [PCI_Recording_Assessment_Sampling_SelfPrep_Principles_Redbook_SANS_Fraud]
- ✅ **Sampling**: البنك ممكن يكون فيه 10,000 سيرفر؛ الـ QSA **مش بيفحص كلهم**؛ بياخد **Sample** حسب:
  - نسبة الـ Systems في الـ Scope.
  - الـ Risk (لو الـ Risk عالي، الـ Sample بيزيد).
  - الـ Standard المكتوب (PCI SSC Sampling Guidance).
- ✅ **Sampling Principles**: الـ Sample لازم يكون **Representative** (يمثل الكل)، و**Documented** (مكتوب ليه اخترته)، و**Diverse** (يغطي أنواع مختلفة: Windows، Linux، Network).
- المحاضر شرح **الـ Self-Preparation**: الـ Assessor لازم يحضر نفسه قبل الـ Assessment: يقرأ الـ Red Book (⚠ PCI DSS Red Book هو كتاب تفسير من PCI SSC/industry)، ويقرأ الـ Vendor Manuals (زي Cisco وIBM وHP).
- ✅ **Principles of Assessment**: الـ Assessor لازم يكون عنده **Independence**، و**Objectivity**، و**Confidentiality**، و**Professional Competence**.
- المحاضر قال: "أول مرة في حياتي أعمل Assessment على IBM Websphere... كنت بقرأ الـ Redbook بتاعه ومش الـ 2000 صفحة".
- ✅ **Fraud Concepts** (من التسجيل): الـ Fraud Monitoring: الـ Issuer بيتابع الـ Pattern (زي مكانين مختلفين في نفس الوقت = Impossible travel).
- المحاضر ختم بـ: "اقرأ الـ Standard كويس، وحضّر نفسك، وافهم المفهوم قبل ما تقرأ التفاصيل".

## S6 — Interview Technique (طريقة المقابلة)  [PCI_Recording_Assessment_Interview_Technique_Oracle_DBA_SharedSYS_Lab]
- ✅ **Interview Technique**: الـ Assessor بيسأل السؤال اللي اجابته المتوقعة **غلط** الأول، عشان يشوف إذا كان الشخص بيتكلم من الخبرة ولا بيقرأ من الـ Procedures.
- ✅ **Shared Accounts (مثال Oracle DBA)**: لو 3 DBAs بيستخدموا نفس الـ Account (SYS) → Finding (Shared account). المحاضر قال: "لو جاوبك حد إن الـ SYS password مع الـ 3 معاهم = غلط".
- ✅ **Operating System Groups**: كل Oracle DBA لازم يكون عضو في **dba group** على الـ OS، ولو يوزر مش DBA ما يكونش فيها.
- ✅ **Authentication Without Password**: مثال Oracle `connect / as sysdba` (OS Authentication) — لازم يتراجع إنه متوقع وموثق.
- ✅ **Interview + Test** = مطلوب: ما ينفعش الـ Assessor يصدق كلام الـ Admin من غير Evidence.
- المحاضر شرح إن **الـ Assessment بيختلف من سيستم لسيستم**، والـ Assessor لازم يعرف كل نوع.
- ✅ **Shifts والـ Passwords**: الـ Password المشترك للـ Account الحرج لازم يتحكم فيه (Dual control، Vault).

## S7 — Change Control و Network Configuration (Assessment)  [PCI_Recording_Assessment_ChangeControl_NetworkConfig_Risk_Statement_Physical_Cameras]
- ✅ **Requirement 6.5.1 / 1.2.2**: أي تغيير على Network Connection أو Configuration لازم يتعمله **Approval** و**Change Control**.
- ✅ **Assessment Procedure** (المحاضر شرح الخطوات):
  1. **Examine documentation**: الـ Network Change Management Procedure موجود؟
  2. **Examine network configuration**: شوف الـ Firewall Rules.
  3. **Identify changes**: شوف آخر تغيير (مثال: Rule اتعملت للـ SSH Port 22 من Switch للـ Card Management System).
  4. **Verify approval**: هل فيه Change Request مقفول بالـ Approval؟
  5. **Interview responsible person** و**examine change control records**.
- ✅ **Risk Statement**: لو Finding، لازم يتكتب "Risk Statement" يوضح الـ Impact والـ Likelihood.
- المحاضر ذكر إن الـ Assessor بيكتب **Finding** لو: Password Policy مش متطبقة، أو الـ Audit مش شغال، أو مفيش Approval.
- ✅ **Physical Cameras**: الـ CCTV لازم يبقى فيه Retention (⚠ 3 شهور في المثال)، وتتراجع في الـ Assessment.
- ✅ **Joining Security Team**: المحاضر حكى تجربة في 2009 لما اتعين في بنك مصر وبدأ يتعلم PCI من الـ Standard.

## S8 — Assessment Procedure Format (PCI SSC ROC)  [من نفس التسجيلات]
- ✅ كل Requirement في الـ ROC فيه: **Requirement** + **Testing Procedure** (مثال 1.1.1.a: Examine documentation؛ 1.1.1.b: Interview)، + **Reporting Instructions**.
- ✅ الـ Assessor بيستخدم **Examine / Observe / Interview** للتحقق من كل Testing Procedure.

## S9 — Finding Wording و Password Policy في الـ DB  [PCI_Recording_DB_Wallet_Encryption_PasswordPolicy_Finding_Wording_Scope_Categories]
- ✅ **Password Policy Finding**: المحاضر شرح إن الـ Oracle كان فيه Password 12 حرف (مطابق للـ Length)، **لكن** مفيش Expiry ولا Lockout ولا Idle Timeout ولا Password History؛ يعني **Partially compliant** — ولازم يتكتب كـ Finding على الـ Parts الناقصة مش على الـ Length.
- ✅ **Finding Wording** (طريقة الكتابة): "The assessor observed that [Table/Column] in [Database/Schema] contains clear card number" — لازم يكون فيه: **What**، **Where**، **Evidence**.
- ✅ **Evidence Notes**: الـ Assessor بيكتب ملاحظاته في نوتس شخصية، والـ Report بيتكتب فيه الـ Finding الرسمي فقط.
- ✅ **Wallet Encryption (Oracle)**: الـ Oracle Wallet بيشفّر الـ Tables؛ الـ Admin اللي عنده Wallet Password يقدر يشوف الـ Clear Data؛ ده **Risk** (الـ Admin مش المفروض يشوف الـ PAN).
- ✅ **Scope Categories**: الـ Assessor بيصنف الـ Systems إلى: CDE، Connected-to، Security-impacting، Out-of-Scope — وكل فئة لها Requirements مختلفة.
- المحاضر قال: "الـ Finding يتكتب بوضوح عشان الـ Client يفهم بالظبط المشكلة فين".

## S10 — Evidence Naming و Interview References و Report Writing  [PCI_Recording_Evidence_Naming_Interview_References_Report_Writing_Not_Applicable_Keys]
- ✅ **Evidence Naming**: كل Evidence لازم يكون ليه **رقم ثابت** (Evidence 1، Evidence 2...) و**اسم واضح** (Playbook، Policy، Screenshot)، و**تاريخ الاعتماد**.
- ✅ **Evidence Repository**: الـ Evidence بيتحفظ في مكان (Repository)، والـ Report بيشاور عليه بالرقم بس.
- ✅ **Interview References**: كل مقابلة ليها رقم، ومعاها: اسم الشخص، التايتل (Network Team Lead، CISO، Junior، Head of IT)، المحاور.
- ✅ **Report Structure**: الـ ROC بيتكتب على مراحل: Scope → Requirement by requirement → Evidence reference → Finding (لو موجود) → Conclusion.
- المحاضر شرح **Not Applicable (NA)**: لازم يتكتب سبب الـ NA (مثال: الـ Wireless مش موجود، فالـ Requirement 2.3 NA)، ولازم يتوثق في الـ Scope.
- ✅ **Keys Documentation**: الـ Keys (Encryption، Signing) لازم يتسجلوا في الـ Report بالـ Location والـ Custodian والـ Algorithm.
- المحاضر قال: "الـ Report بيتعمل من الـ Notes، والـ Notes بتتعمل من الـ Interview والـ Screenshots".
- ✅ **Hardening Standard Reference**: الـ Report بيشاور على الـ CIS Benchmark أو Vendor Hardening Document كـ Reference.

## S11 — Exclusion vs Not Applicable و الـ Cloud Scope  [PCI_Recording_Exclusion_Vs_Not_Applicable_Cloud_Scope_Requirements_5_6]
- ✅ **Exclusion (الاستبعاد من الـ Scope)**: System أو Service **بيتشال من الـ PCI DSS Scope** لأنه مش بيعالج/ينقل/يخزن Card Data ومعزول عنه بـ Segmentation موثق ومثبت بالـ Pentest. ده **ماينفعش يتعمل بمزاج**.
- ✅ **Not Applicable (NA)**: الـ **Requirement** مش بتنطبق على الـ Environment (مثال: مفيش Wireless → Requirement 2.3 NA؛ مفيش Custom Software → 6.2 NA). الـ NA **لازم يتبرر** في الـ ROC.
- ✅ **الفرق**: Exclusion = **Systems**؛ NA = **Requirements**.
- المحاضر شرح **Cloud Scope**: لو الـ Entity بتستخدم Cloud Provider، الـ **Shared Responsibility Matrix** بيحدد: الـ Physical (Requirement 9) بيروح للـ Provider، والـ Logical (Requirement 7، 8، 10) بيفضل على الـ Entity.
- ✅ لازم يكون فيه **AOC من الـ Cloud Provider** (PCI DSS Compliant) ومراجعة الـ Responsibility Matrix.
- ✅ **Requirements 5 & 6** في الـ Cloud: Anti-malware و Secure Development بيفضلوا على الـ Entity لو هي بتعمل Development أو بتشغل Application.
- المحاضر قال: "الـ Exclusion ما يكونش مبني على ريسك أو تكلفة؛ لازم يبقى مبني على Segmentation حقيقي".

## S12 — Authenticated Scans و Sampling و Evidence Repository (Assessment)  [PCI_Recording_Internal_External_Scans_Authenticated_Sampling_Evidence_Repository_Policies]
- ✅ **Internal Scan Assessment**: الـ Assessor بيتحقق إن الـ Scan اتعمل **Authenticated**، وإن كل Critical/High اتحلوا، وإن الـ Rescan اتعمل (11.3.1).
- ✅ **External Scan (ASV)**: الـ Scan بيتعمل Unauthenticated (من برا)، والـ Report بيتقدم للـ QSA.
- ✅ **Evidence Repository**: الـ Assessor لازم يوصف الـ Repository اللي فيه الـ Evidence (اسم البوابة، مكانها، إزاي مؤمنة: Encryption، Access Control).
- ✅ **Sampling Rules**: الـ Assessor بيتحقق من: Sample الـ Systems (بناءً على Risk والـ Type)، وSample الـ Scans (Quarter-based).
- المحاضر قال إن الـ Scan المكتوب "Authenticated" لازم يتحقق منه بالـ Scanner Config (credentials).
- ✅ **Critical & High**: لازم يتحلوا ويتعملهم Rescan؛ Medium & Low بيتعملهم **Target Risk Analysis** بـ Time Frame.
- ✅ **Retention**: الـ Evidence لازم يتحفظ **3 سنين** (⚠ حسب المحاضر).
- ✅ **Scanning Frequency مختلفة لكل Asset**: Internal scan Quarterly؛ External ASV Quarterly؛ Pentest Annual.

## S13 — Major Change و ASV Scope  [PCI_Recording_Major_Change_Reschedule_IVR_Abbreviation_ASV_Scope]
- ✅ **Major Change**: لو حصل تغيير كبير في الـ Environment، لازم يتعمل **Reschedule** لكل الـ Activities (Pentest، Scan) عشان تتعمل بعد التغيير.
- ✅ **External ASV Scan بعد Major Change**: لازم يتعمل **بعد أي تغيير كبير على الـ Public IPs** (مش الـ Internal IP).
- ✅ **الـ Scope بتاع الـ External أصغر بكتير من الـ Internal** (الـ Internal ممكن يشمل 1000 Server، الـ External بيشمل الـ Public IPs بس).
- ✅ **ASV (Approved Scanning Vendor)**: قايمة بيحتفظ بيها PCI SSC؛ لازم الـ Scanner يكون منها.
- المحاضر نبه إن **IVR** اختصار شائع عند البعض بس **مش مصطلح في المعيار** (المعيار بيستخدم Internal Vulnerability Scan)؛ ⚠ ماتستخدمهوش في الـ Report.

## S14 — Not Applicable Rollup و Compensating Control و Partial Assessment  [PCI_Recording_NA_Rollup_CompensatingControl_Partial_Business_Description]
- ✅ **NA Rollup (تجميع الـ NA)**: لو كل Requirement فرعي ضمن Requirement كبير = NA، الـ Requirement الكبير ياخد NA (مش كل فرعي منفصل).
  - مثال: لو Requirement 3 كله NA (مفيش داتا كارت مخزنة)، يتكتب "Requirement 3 — NA" بسبب واضح.
  - ✅ **مش** لازم تكتب 3.1 و3.1.1 و3.1.2 كل واحد NA لو الكل NA.
- ✅ **Partial Requirement NA**: لو الـ Requirement فيه جزء NA وجزء مطبق، يتكتب الجزء المطبق بس، والجزء NA بسبب واضح.
  - مثال: "3.5.1 NA — the entity does not store card numbers".
- ✅ **Compensating Control في الـ Report**: لو Requirement مش متحقق، الـ Compensating Control يتكتب بالتفصيل (Constraint، Objective، Risk، Control، Validation).
- ✅ **Partial Assessment**: لو الـ Assessor عمل Assessment جزئي (مش كامل)، الـ Requirements اللي ما اتعملش عليها Test تتكتب "Not Tested" مش "Compliant".
- ✅ **Business Description**: الـ Report لازم يكون فيه وصف للـ Business (البزنس بتاع الـ Entity) وده بيتكتب في الـ Section 2.
- المحاضر قال: "لو Requirement 10 فيه فايندنج مش متحلة، ده Non-compliant؛ لو مش متعملة، ده Not Tested".

## S15 — Evidence Schema و Table/Column Discovery و Clear PAN Export  [PCI_Recording_Notes_Evidence_Schema_Table_Column_Discovery_ClearPAN_Export]
- ✅ **Discovery Process**: لما الـ Assessor يفتح Database، يسجل: **Schema Name → Table Name → Column Name** عشان يقدر يرجع للمكان بالدقة.
- ✅ **Finding Granularity**: الـ Finding يتكتب على **Table/Column** محدد مش على "الـ Database كلها".
- ✅ **Continuous vs Periodic**: لو الـ Scan اتعمل مرتين بس في السنة = Finding (مش Continuous)؛ لو اتعمل كوارتر ومفيش Remediation للـ Critical = Finding.
- المحاضر شرح **Requirement 3 vs Database Finding**: لو الـ Database **انكريبتد** (الـ PAN مشفر)، مفيش مشكلة في Req 3؛ لو PAN كلير → Finding في Req 3.5.1.
- ✅ **Interview Notes**: الـ Assessor يكتب اسم الشخص اللي قابله، وتايتله، وتاريخ اللقاء (من غير رقم التليفون في الـ Report).
- المحاضر قال: "ما ينفعش تعمل Assessment على مكان وترجع تكتب بدون ما تفهم البيزنس؛ لازم تفهم كل حاجة وأنت في المكان".
- ✅ **Agenda للـ Meetings**: الـ Assessor بيعمل Agenda لكل Meeting (Network، Database، Application، Physical) بالـ Requirements المطلوبة وبالـ Evidence.

## S16 — Onsite و Remote Locations و Scope Finding  [PCI_Recording_Onsite_Remote_Locations_Scope_Finding_ImproperStorage_Recommendations]
- ✅ **Locations Scope**: كل Location فيه Card Data لازم يتحدد: **Data Center**، **Branch** (فرع فيه كروت)، **Processing Center**، **Archive Room**، **Remote site** (فرع بعيد).
- ✅ **Remote Locations**: لو فيه مكان بعيد (مثلاً فرع أو مكتب بعيد)، الـ Assessor ممكن يعمل **Interview عن بُعد** (Online Meeting) بس لازم يتوثق.
- ✅ **Service Provider Locations**: لو الـ Service Provider مش PCI Certified، الـ Assessor لازم يروح بنفسه (Onsite) أو يعمل Audit للـ Outsourced Services.
- ✅ **Scope Report Structure**: التمبلت بيتكتب فيه: Scope Summary، Locations، Systems، Data Flows، Connected systems، Excluded (مع السبب).
- ✅ **Finding Prioritization**: الـ Findings بتترتب من **Critical** (لو فيه داتا كلير) لـ **Low**؛ والـ Critical بيتعالج فوراً.
- المحاضر قال: "الـ Finding الأول لازم يكون Data Protection (PAN storage) لأنه الأخطر".
- ✅ **Improper Storage Finding**: لو لقيت PAN مكتوب على ورقة أو مخزن في Excel غير مشفر أو في Folder مفتوح → Finding على Req 3.
- المحاضر ذكر **Recommendations**: لازم كل Finding يتكتب معاه Recommendation (الحل المقترح) وTime frame.

## S17 — Payment Channels و Excluded CMS و Risk Acceptance و Regulator Scope  [PCI_Recording_Payment_Channels_Excluded_CMS_Risk_Acceptance_Regulator_Scope]
- ✅ **Payment Channels**: Card Present (POS، ATM، Contactless، Tap/Swipe/Chip)، Card Not Present (E-commerce، Mail Order / Telephone Order MOTO)، و**Mobile Payments** (Biometric / NFC).
- المحاضر ذكر **MOTO** (Mail Order / Telephone Order): الكارت بيتدخل بالتليفون أو بالبريد؛ مش موجود في الـ Scope لو ما بيخزنش الداتا.
- المحاضر ذكر مثال: بصمة الإيد (Biometric Payment) في أفريقيا.
- ✅ **Excluded CMS**: لو فيه CMS (Card Management System) متعمل له **Exclusion** بسبب إنه Outsourced ومتعزل بـ Segmentation موثق.
- ✅ **Risk Acceptance**: لو فيه Risk مقبول من الإدارة، لازم يتوثق بـ Memo مكتوب وموقع من Senior Management.
- ✅ **Regulator Scope**: البنك المركزي (CBE) ممكن يطلب Requirements إضافية؛ الـ Assessment بيتعمل حسب الـ Regulator's requirements بالإضافة لـ PCI.
- ✅ **Scoping Method (Assessor)**: الـ Assessor بيعمل Scoping بناءً على **Segmentation** (الشبكة)؛ ده الـ Basis.
- المحاضر قال: "الـ Scope بيتحدد بالـ Network Segmentation مش بالبزنس؛ لو السيستم منفصل بالـ Network، هو خارج الـ Scope".
- ✅ **Assessor Independence**: الـ Assessor لازم يكون مستقل ومش عمل Consulting لنفس العميل (زي S3).

## S18 — الـ Quarters والـ Missed Scans و Backdating و الأخلاقيات  [PCI_Recording_Quarter_Counting_Missed_Scans_Backdating_Evidence_Ethics]
- ✅ **Quarter Counting**: الـ Assessment بيحسب الـ Quarters بالتاريخ الفعلي؛ كل Quarter = 3 شهور، ولازم يكون فيه Evidence لكل Quarter مش لـ 4 Quarters وهمية.
- ✅ **Missed Scans**: لو Scan اتفوّت في Quarter، ده **Finding** (Non-compliant لـ 11.3.1)؛ مش ممكن يتعوض بعدين بتاريخ قديم.
- ✅ **Backdating (ممنوع)**: **ممنوع تكتب تاريخ قديم على Evidence أو Report** عشان تبين إن الـ Scan اتعمل في وقته. ده Violation أخلاقي وقانوني.
- المحاضر قال: "لو الـ Client فاتته Quarter، الحل الصح: يعمل Scan دلوقتي، ويكتب الـ Finding إن الـ Quarter اتفوتت، ويعمل Risk Analysis".
- ✅ **Ethics للـ Assessor**: الـ Assessor مش بيكتب حاجة غلط عشان يرضي العميل؛ الـ Assessment لازم يكون Objective.
- ✅ **Evidence Integrity**: الـ Evidence يتاخد بالتاريخ الحقيقي، ومتخرجش منه أي حاجة.

## S19 — PAN Masking في الـ Assessment و الـ Reporting  [PCI_Recording_Req3_4_PAN_Masking_Assessment_Reporting]
- ✅ **BIN (Bank Identification Number)**: أول 6 أرقام (أو 8 حسب البنك). بيحدد نوع الكارت والـ Issuer.
- ✅ **PAN Display Masking (3.4.1)**: المعيار بيسمح بعرض: **BIN + آخر 4 أرقام** بس (أو أقل حسب الـ Business Need)؛ الباقي لازم يتعمله Mask (XXXX).
- ✅ **Test Procedure**: 
  1. اتأكد إن الـ Policy بتقول إن الـ Masking مطلوب.
  2. شوف الـ System Configuration (إزاي الـ Masking متعمل).
  3. شوف الـ Screenshots بعينك.
- ✅ **الهدف**: إن الـ Screen ما يتصورش ولا يتشافش من حد مش مصرح له (Shoulder surfing / Screen capture).
- ✅ **Access Control للـ Full PAN**: مسموح بس للـ Users اللي محتاجينه للـ Business (Settlement، Fraud، Chargeback).
- المحاضر قال: "لو فيه Screen بيعرض Full PAN على Application → Finding" — و"الـ Risk ده متعمله Compensating Control: Role-based access".
- ✅ **Reporting**: الـ Assessor بيكتب الـ Finding بـ Location (Screen name)، والـ Evidence (Screenshot ومرجع الـ Configuration).

## S20 — Change Review (Manual vs Automated) و Secure Code Review  [PCI_Recording_Req6_Changes_Manual_vs_Auto_Review_Evidence]
- ✅ **Manual Code Review**: مراجعة الكود سطر بسطر بواسطة Developer أو Pentester — بيكشف الـ Logic Flaws.
- ✅ **Automated Code Review (SAST)**: أداة (زي SonarQube أو Checkmarx) بتعمل Scan للكود وبتطلع Vulnerabilities تلقائياً.
- ✅ **Secure Code Review (6.2.3)**: لازم يتعمل Review للكود (Manual أو Automated أو الاتنين) **قبل الـ Release**، والـ Review لازم يتعمل بواسطة شخص غير المطور (Independent) أو Senior.
- ✅ **Major Change**: أي تغيير كبير (Code/Function) لازم يتعمله: Code Review + Vulnerability Scan + Pentest.
- ✅ **Minor Change** (مثال: تغيير Logo): مش محتاج Pentest، بس Review بسيط.
- ✅ **Dynamic & Static Testing**: الـ Static = بيتعمل على الكود بدون تشغيل (SAST)؛ الـ Dynamic = بيتعمل وقت التشغيل (DAST).
- المحاضر قال: "الـ Frontend (JavaScript) بيتعمل له Review؛ الـ Backend (Server-side) ممكن يبقى Third-party، ولازم يتعمل له Evidence".
- ✅ **Third-party Software**: بيتعمل له Review بالـ Vendor Report أو Penetration Report.

## S21 — الـ Retention 90 يوم و Card Destruction و Access Revocation و الـ Visitors (Req9 Assessment)  [PCI_Recording_Retention_90Days_Card_Destruction_AccessRevocation_Visitors]
- ✅ **90-Day Rule**: لو الـ Access Badge أو الـ Physical access ما اتستخدمش لمدة **90 يوم** → لازم يتعمل له **Revocation** (إلغاء). الـ Review بيتعمل كل 90 يوم.
- ✅ **Access Revocation**: لما موظف يخرج من الشركة، الـ Access لازم يتلغي **فوراً** (في نفس اليوم).
- ✅ **Visitor Logs** لازم تتحفظ **3 شهور** على الأقل (⚠ حسب المحاضر).
- المحاضر شرح مثال حساب: لو النهارده 1/12، الـ 90 يوم = 1/9. أي Record أقدم من 1/9 لازم يتمسح أو يتراجع.
- ✅ **Card Destruction (الكارت الفيزيكال)**: الكارت المرتجع أو الملغي لازم يتعمله **Destruction** (Cross-cut Shredder أو Incineration) مع تسجيل (Log).
- ✅ **Pre-sealed Card Stock**: الكروت الفاضية (Blank cards) والـ PIN Mailers محتاجة **Inventory وControl** زي أي Media.
- المحاضر قال: "الـ PIN Mailer ممكن يتحط في Secure Storage ويتحسب الـ Inventory بتاعه".

## S22 — SAD Storage و Compensating Control و Assessment Jobs  [PCI_Recording_SAD_Storage_Compensating_Control_Assessment_Jobs]
- ✅ **Finding Example**: "The assessor observed that sensitive authentication data (CVV, PIN Block) is being stored in clear text file in multiple locations". ده **Finding** على Req 3.3.1.
- ✅ **Recommendation**: "Remove the SAD after authorization" + "Implement secure deletion" + "Review logs and backups".
- ✅ **Compensating Control للـ SAD**: المحاضر قال إن الـ SAD **مفيش Compensating Control لها** (Not eligible for customized approach) — الحل الوحيد: الحذف.
- ✅ **Risk Rating vs Compliance**: المحاضر قال: "الـ Risk Rating مش بيحدد Compliance؛ الـ Compliance بيتحدد بالـ Requirement نفسه". لو فيه SAD مخزن = Non-compliant بغض النظر عن الـ Risk.
- المحاضر شرح **Assessment Job Roles**: الـ Assessor، الـ Team Lead، الـ QA Reviewer، الـ Client Contact. كل واحد ليه مسؤولية واضحة.
- ✅ **Report Review Cycle**: الـ Report بيتراجع أكتر من مرة (Draft → Review → Final) قبل ما يتوقع.
- المحاضر قال: "الـ Assessment مش بيخلص بالـ Finding؛ بيخلص بالـ Retest بعد الـ Remediation".

## S23 — Scope Encryption و PIN Flow و Card Issuance و Chargeback (Scoping)  [PCI_Recording_Scope_Encryption_PINFlow_CardIssuance_Chargeback]
- ✅ **Scope بيشمل**: كل الـ Systems اللي بتعالج أو تخزن أو تنقل: PAN، Expiry، CVV، PIN Block، Track data.
- ✅ **PIN Flow في الـ Scope**: ATM/POS → Switch → HSM → Issuer → Core Banking. كل Component في الـ Flow في الـ Scope.
- ✅ **Card Issuance في الـ Scope**: CMS + Card Production + Personalization + Delivery.
- ✅ **Chargeback**: عملية طلب استرداد من العميل؛ البنك بيرجع الـ Transaction ويراجع الـ PAN والـ Evidence. الـ Chargeback System في الـ Scope لو بيعرض PAN.
- المحاضر قال: "الـ Encryption هو الـ Control اللي بيخلي الـ System Scope مخفف، بس لازم الـ Keys تكون منفصلة".

## S24 — Scope QA (Essam) و Scoping NetAudit  [PCI_Recording_Scope_QA_Essam، PCI_Recording_Scoping_NetAudit]
- ✅ **Scoping QA**: سؤال وجواب بين الـ Assessor والـ Client على الـ Scope: هل فيه أي System خارج الـ Scope؟ ليه؟ إزاي اتأكدت؟
- ✅ **Scoping via Network Audit**: الـ Assessor بيعمل Network Audit (Traceroute، Port scan من Out-of-Scope إلى CDE) عشان يتأكد إن الـ Segmentation شغال.
- ✅ **Evidence للـ Scoping**: Network Diagram + Firewall rules + Test results.

## S25 — SAQ vs ROC و Volume Tiers و Validated Apps  [PCI_Recording_SAQ_vs_ROC_Volume_Tiers_Segmentation_Test_Environment_Validated_Apps_Card_Data_Matrix]
- ✅ **ROC (Report on Compliance)**: تقرير كامل بيعمله QSA، لازم للـ Merchants/Banks الكبار (Level 1).
- ✅ **SAQ (Self-Assessment Questionnaire)**: استبيان بيعمله الـ Merchant بنفسه، للـ Merchants الصغيرين (Level 3/4) ⚠ (حسب Visa/MC Levels).
- المحاضر قال: "الـ ROC بيتكتب كامل، الـ SAQ أصغر بكتير وفيه الـ Requirements اللي ينفع تطبق على الـ Merchant".
- ✅ **Volume Tiers** (حسب عدد الـ Transactions سنوياً): Level 1 (> 6 مليون)، Level 2 (1–6 مليون)، Level 3 (20,000–1 مليون E-com)، Level 4 (< 20,000) ⚠ (أرقام Visa المعروفة، محتاجة تأكيد).
- ✅ **Validated Apps (PA-DSS)**: البرامج اللي متعتمدة من PCI (زي POS applications) بتتعامل مع الـ Card data؛ استخدام برنامج Validated بيقلل المخاطر.
- ✅ **Test Environment**: الـ Test Environment مش في الـ Scope لو مفيهوش Live Card Data (Dummy Data)؛ لو فيه Live Data → في الـ Scope.
- المحاضر قال: "التست انفايرمنت لو فيها داتا حقيقية، تبقى زي البرودكشن في الـ Scope".
- ✅ **Card Data Matrix**: جدول بيحدد الـ Data Elements (PAN، CVV، Expiry، Name) ومكانها ومدة التخزين.
- ✅ **Business Process Changes**: أي تغيير في الـ Business Process لازم يتراجع إذا أثر على الـ Scope.

## S26 — Switch Dependencies و Ledger و Debit/Credit و Emergency Contacts  [PCI_Recording_Switch_Dependencies_Ledger_Debit_Credit_Emergency_Contacts_Interview_Questions]
- ✅ **Switch Dependencies Map**: الـ Switch بيعتمد على: HSM (للـ PIN)، Core Banking (للـ Balance)، CMS (للـ Card Status)، Fraud System (للـ Monitoring)، Network (Visa/MC/Meeza)، Reconciliation.
- ✅ **Ledger Interface**: الـ Interface اللي بيربط الـ Switch بالـ Core Banking (الـ General Ledger) عشان يسجل الـ Debit/Credit.
- ✅ **Debit vs Credit Card**: الـ Debit بيخصم من الحساب الجاري؛ الـ Credit بيخصم من الـ Credit Limit. الـ Authorization بيتحقق من النوع.
- ✅ **Emergency Contacts**: لازم يكون فيه قايمة **Emergency Contacts** (أرقام الطوارئ للـ Vendors والـ Network والـ Management) محدثة ومتوقعة.
- ✅ **Interview Questions** (المحاضر ذكر أسئلة نموذجية):
  - إيه الـ Systems اللي بتعالج الـ Card Data؟
  - مين مسؤول عن الـ Switch؟
  - إزاي بتعمل Authentication للـ Admins؟
  - إزاي بيتعمل الـ Logging؟
  - إزاي بتتعامل مع Incidents؟
- ✅ **Authentication للـ Switch Admin**: MFA مطلوب (R08).

## S27 — Scoping الـ Tokenization و TPSP و Inventory و Quarterly Scans  [PCI_Recording_Tokenization_Masking_TPSP_Scope_Inventory_Quarterly_Scans]
- ✅ **Tokenization Scope**: لو الـ Token Vault بيخزن الـ PAN → الـ Vault في الـ Scope؛ الـ Systems اللي بتستخدم الـ Token بس (مش بتعرف الـ PAN) → Out-of-Scope لو الـ Tokenization صح.
- ✅ **TPSP (Third-Party Service Provider)**: كل TPSP بيعالج Card Data → Scope، ولازم يكون عنده AOC.
- ✅ **Inventory**: كل الـ Systems في الـ Scope لازم يتسجلوا في Inventory مع الـ Owner، والـ Function، والـ Location.
- ✅ **Quarterly Scans**: Internal Scan و External ASV Scan كل Quarter (11.3).
- المحاضر قال: "الـ Tokenization بيقلل الـ Scope بشكل كبير لو اتعمل صح".

## S28 — TPSP Hosting و AOC و Log Retention و NTP Review  [PCI_Recording_TPSP_Hosting_AOC_LogRetention_NTP_Review]
- ✅ **TPSP Hosting**: لو الـ Entity بتستخدم Hosting Provider، لازم يكون عنده AOC (PCI DSS compliant) وبيتراجع كل سنة.
- ✅ **Log Retention**: 12 شهر (3 شهور online) — ولازم الـ TPSP يلتزم بيه بالعقد.
- ✅ **NTP Review**: الـ Assessor بيتحقق إن كل الـ Systems (عند الـ TPSP وعند الـ Entity) متزامنة على Time Server موثوق.

## S29 — Technical Segmentation و Host Firewall و Compensating Control للـ Segmentation  [PCI_Recording_Technical_Segmentation_HostFirewall_Compensating_SupportingSystems]
- ✅ **Segmentation بالـ Host Firewall**: لو الـ Systems على نفس الـ VLAN/Subnet، ممكن يتعمل **Host-based Firewall** على كل Server (زي iptables أو Windows Firewall) عشان يعزل بينهم.
- ✅ **Virtual Firewall** (زي NSX أو Virtual Appliance): بيعمل Segmentation على مستوى الـ Hypervisor.
- المحاضر قال إن ده **Compensating Control** لو الـ Segmentation الفيزيقي أو الـ VLAN مش متاح: لازم يتوثق، ويتعمل له Testing، ويتراجع.
- ✅ **Segmentation مش Requirement مباشر**: المحاضر قال: "Segmentation مش Mandatory في PCI، بس **بيقلل الـ Scope** لو اتعمل صح ويتثبت بالـ Pentest". ⚠ ده تفسير المحاضر؛ المعيار بيقول إن لو عملت Segmentation لازم تتعمل له Pentest (11.4.5).
- ✅ **Supporting Systems**: أنظمة زي Active Directory وDNS وNTP وBackup — لو بتخدم الـ CDE، بتدخل في الـ Scope (حتى لو ما بتخزنش PAN).
- ✅ **Technical Controls بين Out-of-Scope و CDE**: Firewall، ACL، Jump Server، Host Firewall — ولازم يتثبت إنهم شغالين بـ Pentest.

## S30 — Unix و Databases و Network Devices (12 Requirement Assessment Flow)  [PCI_Recording_Unix_Databases_NetworkDevices_12Req_Assessment_Flow]
- ✅ **أنواع Unix**: AIX (IBM)، HP-UX (HP)، Solaris (Oracle)، وLinux distros (RedHat، Ubuntu، SUSE، Fedora) — ⚠ المحاضر قال إن Linux بيتعامل معاه كـ Unix family.
- ✅ **HP NonStop**: أنظمة Fault-tolerant بتتشغل 24/7 من غير Restart، مستخدمة في الـ Critical systems (زي Core Banking في بعض البنوك).
- ✅ **AS/400 (IBM i)**: نظام Legacy مستخدم في بعض البنوك؛ لازم يتعمله Assessment مخصص.
- ✅ **z/OS (IBM Mainframe)**: نظام Mainframe مستخدم في بعض البنوك الكبيرة.
- ✅ **Databases**: Oracle، MS SQL Server، PostgreSQL، MySQL، MongoDB، DB2، Cassandra ⚠ (المحاضر ذكر أسماء بتكرار).
- ✅ **Network Devices**: Cisco، Juniper، Fortinet، Palo Alto، Checkpoint، Huawei، Aruba ⚠ (المحاضر ذكر).
- المحاضر شرح **Assessment Flow**: لكل System: (1) Hardening Standard، (2) Patching، (3) Authentication، (4) Authorization، (5) Logging، (6) Encryption، (7) Backup، (8) Network segmentation، (9) Vulnerability scan، (10) Documentation، (11) Change control، (12) Incident response.
- ✅ **Oracle DB**: الـ Assessor بيشوف Users، Roles، Profiles، Audit settings، Encryption (TDE)، Password policy.
- ✅ **Windows/Linux**: Hardening، Audit policy، Local users، Services، Patches.

## S31 — CDE Access Spoofing و DataFlow Rules و Central Bank Vendor Selection (من التسجيلات المتنوعة)  [PCI_Recording_CDEAccess_Spoofing، PCI_Recording_DataFlow_Rules، PCI_Recording_CentralBank_Vendor_Selection_KickOff_Agenda_Walkthrough_Order]
- ✅ **CDE Access Spoofing**: لو حد بيحاول يعمل Spoof للـ IP اللي مسموح بيه يدخل الـ CDE → لازم Anti-spoofing (1.4.3).
- ✅ **Data Flow Rules**: كل Data Flow لازم يتوثق من المصدر للوجهة، والـ Rules بتحدد: أي Source مسموح، أي Destination، أي Port، أي Protocol.
- ✅ **Central Bank Vendor Selection**: البنك المركزي بيختار Vendor للـ Assessment أو الـ Processing؛ الـ Kick-off meeting بيتعمل فيه Agenda: Scope، Timeline، Team، Deliverables.
- ✅ **Walkthrough**: الـ Assessor بيعمل Walkthrough للـ Process من الـ Start للـ End مع الـ Client.
- ✅ **Order of Assessment**: Network → System → Database → Application → Physical → Process.

## S32 — OS Versions و Java (تفاصيل تقنية)  [PCI_Recording_OS_Windows_Linux_Versions_Java_Assessment]
- ✅ الـ Assessor لازم يعرف **Version والـ Patch Level** لكل OS وDatabase وApplication وJava وغيرها — لأن الـ Vulnerability Database بيعتمد على الـ Version.
- ✅ **Java**: لازم يبقى Version مدعوم (Supported) وفيه Security Patches؛ Java 8 Update القديم أو Java 6 ممنوع.
- ✅ **End-of-Life (EOL)**: أي Version خرجت من الـ Support → Risk Acceptance أو Upgrade.

## S33 — ملحق: CDE Access Spoofing، Data Flow Rules، Central Bank Vendor Selection، Consecutive Years، Scoping NetAudit  [تسجيلات متنوعة]
- ✅ **CDE Access Spoofing**: الوصول للـ CDE لازم يكون **Restricted** للـ Components المصرح لها بالـ Public Access؛ الـ CMS مش مسموح يتوصله من الـ Laptop مباشرة، لازم يبقى عن طريق **Jump Server** أو **Gateway** مصرح بيه.
- ✅ **Anti-spoofing (1.4.3)**: الـ IP Spoofing لازم يتمنع على الـ Perimeter.
- ✅ **Data Flow Rules**: كل Data Flow لازم يتوثق (من أين، إلى أين، أي بروتوكول، أي Port، وكم مرة). الـ Data Flow Diagram ملزم بـ Requirement 1.2.4 مش بس الـ Network Diagram.
- ✅ **Central Bank Vendor Selection**: البنك المركزي (CBE) ممكن يطلب التعاقد مع QSA معتمد، وبتتعمل Kick-off meeting بـ Agenda (Scope، Timeline، Evidence، Team).
- ✅ **Consecutive Years Rule**: المحاضر قال إن الـ QSA يحدد عدد السنين المتتالية (Consecutive Years) اللي اشتغل فيها مع نفس الـ Entity، وده ممكن يكون مطلوب للـ Independence (بعد عدد معين لازم يتغير).
- ✅ **Scoping NetAudit**: Network audit (فحص الشبكة) بيتعمل عشان يتأكد إن النتورك دياجرام مطابق للـ Reality، والـ Asset Inventory مطابق، والـ Owners معروفين.
- ✅ **Interview Plan لـ Network**: الـ Assessor بيسأل: هل عندك Network Diagram؟ هل هو Approved؟ هل هو Updated؟ هل هو مطابق للـ Expiry؟
