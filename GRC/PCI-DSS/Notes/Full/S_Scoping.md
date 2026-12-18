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
