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

