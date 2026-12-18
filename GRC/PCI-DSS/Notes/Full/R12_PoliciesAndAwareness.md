# R12 — Requirement 12: السياسات، التوعية، وإدارة المخاطر والـ Vendors

> ⚠ = محتاج تأكيد أو التفريغ فيه غلط محتمل. ✅ = متراجع في PCI DSS v4.0.1 (12.1.1 Policy، 12.5.2 Scope، 12.6.1 Awareness، 12.8.1 TPSP list، 12.10.1 Incident response).
> المصادر: Req12_ChangeMgmt ✅ (جزء)، SecurityAwareness_Induction_Annual_ThirdParty_Responsibility ✅ (جزء). ⚠ الجزء الأخير من التسجيلين اتقطع في التفريغ.

## 12.1 — السياسات (12.1.1)
- ✅ لازم يكون عندك **Information Security Policy** مكتوبة، موافق عليها من الإدارة العليا، ومنشورة، ومحدثة، ومعروفة لكل الموظفين اللي ليهم علاقة بالـ CDE.
- المحاضر قال: الـ 12 Requirement كلها بتتكتب في Policy واحدة أو متفرقة (ممكن تبقى Document واحد اسمه "Information Security Policy").
- ✅ **12.1.2**: الـ Roles والـ Responsibilities لازم تتوثق في الـ Policy (مين مسؤول عن الـ Network، مين عن الـ Access، مين عن الـ Logs).

## 12.2 — Acceptable Use Policy (AUP)
- ✅ الـ **Acceptable Use Policy** بتوضح الاستخدام المسموح للـ Technology (زي الإيميل والإنترنت والـ USB).
- المحاضر قال: الـ AUP لازم يوضح إن الموظف ممنوع يعمل Copy للـ PAN على USB أو يبعته على الإيميل.

## 12.3 — Risk Assessment (12.3.x)
- ✅ لازم يكون عندك **Targeted Risk Analysis (TRA)** لكل Requirement فيها **Frequency** مرن (زي 9.5.1.2 و5.3.1 و12.x).
- ✅ الـ TRA بيتعمل مرة في السنة على الأقل وبيتوثق.
- المحاضر قال: الـ TRA لازم يتعمل لكل حاجة فيها حرية في التكرار (Frequency) أو الطريقة (Method)، ويتوثق فيه الـ Rationale.

## 12.4 — الـ Executive Accountability (12.4.1 / 12.4.2)
- ✅ **12.4.1**: الإدارة العليا (Executive Management) مسؤولة عن الـ PCI DSS Compliance، وده لازم يتوثق (Charter أو Job Description).
- المحاضر قال: لازم يبقى فيه **Charter** للـ PCI DSS Project يوضح دور كل قسم: IT، Infosec، Pentest، Compliance، Information Management.
- ✅ **12.4.2**: Reviews كل 3 شهور تتأكد إن الناس بتعمل مهامها حسب الـ Policy (Log Review، Config Review، Scan، Incident Response).

## 12.5 — PCI DSS Scope (12.5.2)
- ✅ **12.5.2**: الـ **Scope** لازم يتوثق ويتراجع **كل 12 شهر** وبعد أي تغيير كبير (Significant Change).
  - المحاضر قال: الـ Scope بيتحدد بـ **Data Flow** و**Network Diagram** و**Asset Inventory**.
  - ✅ الـ **Inventory** لازم يتحدث ويشمل كل الـ System Components في الـ Scope وكل وظيفة (Function) بتاعته.
- المحاضر قال: الـ Scope Review بيشمل **Systems** و**Data** و**People** و**Processes**.

## 12.6 — Security Awareness (12.6.1 / 12.6.3)
- ✅ **12.6.1**: لازم يكون فيه برنامج **توعية أمنية رسمي** لكل الموظفين.
- ✅ **12.6.3**: الموظفين لازم يتعملهم **Awareness Training** عند التعيين (**Induction**) ومرة كل **سنة** (Annual).
  - المحاضر قال: الـ Training بيتعمل عن طريق: فيديو، مقالات، محاضرة، أو Phishing Simulation.
  - ✅ الموظف لازم يوقع إنه قرأ الـ Policy وفهمها (**Acknowledgment**).
- المحاضر قال: الـ Training لازم يشمل: Phishing، Social Engineering، Password Hygiene، Clean Desk، Physical security.

## 12.7 — Personnel Screening (12.7.1)
- ✅ قبل التوظيف في الأماكن الحساسة، لازم يتعمل **Background Check** (فحص خلفية) حسب القانون المحلي.
- المحاضر قال: "الـ Background check مش دايماً إجباري في كل الدول؛ حسب القانون."

## 12.8 — Third-Party Service Providers (TPSP) (12.8.x)
- ✅ **12.8.1**: لازم يكون فيه **List** بكل الـ TPSPs (Third-party Service Providers) اللي بيتعاملوا مع الداتا أو الـ CDE، ومعاها وصف الخدمة.
- ✅ **12.8.2**: لازم يكون فيه **Written Agreement** مع كل TPSP بيوضح: مسؤولية الـ Card Data، والـ Security، ومين مسؤول عن إيه.
- ✅ **12.8.3**: الـ TPSP لازم يكون عنده **Due Diligence** قبل التعاقد (Vendor Selection).
- ✅ **12.8.4**: الـ TPSP لازم يتراجع **كل 12 شهر** (Monitor compliance status).
- ✅ **12.8.5**: لازم يبقى معروف **أي Requirement بتتعمل من الـ TPSP وأي Requirement بتتعمل من الـ Entity** (Responsibility Matrix).
- المحاضر شرح **Shared Responsibility** بمثال Cloud: الـ Cloud Provider مسؤول عن الـ Physical Security، والـ Entity مسؤولة عن الـ Logical Controls.
- ✅ **AOC من الـ TPSP**: لازم يكون عند الـ Entity **Attestation of Compliance (AOC)** من الـ Provider.

## 12.9 — Incident Response (12.10.x)
- ✅ **12.10.1**: لازم يكون فيه **Incident Response Plan** موثق ومختبر.
- ✅ الـ IR Plan لازم يشمل: **Roles، Communication، Containment، Eradication، Recovery، Lessons learned**.
- المحاضر قال: الـ IR Plan بيتراجع ويتختبر **كل سنة** (Annual Test).
- ✅ **12.10.2**: الـ Plan لازم يتراجع ويتحدث بعد كل حادثة.
- ✅ **12.10.7**: لو اكتشفت PAN في مكان مش مفروض يكون فيه (Unexpected PAN)، لازم يتعمل **Response Procedure** (Remove/Secure).

## 12.10 — Change Management و Policies (من ChangeMgmt)
- المحاضر شرح إن الـ **Network Change** لازم يتعمله:
  1. **Business Justification** (سبب التغيير).
  2. **Approval** (موافقة).
  3. **Testing** (اختبار).
  4. **Implementation** (تنفيذ).
  5. **Rollback Plan** (خطة الرجوع).
  6. **Documentation** (توثيق).
- المحاضر قال: الـ **Change Request (CR)** لازم يتعمل له Ticket (زي ServiceNow أو Jira) فيه كل التفاصيل.
- ✅ لو فيه Change على الـ Network Security Controls، لازم يتوثق فيه الـ Impact على الـ PCI DSS Scope.
- ✅ **12.5.2 / Change**: أي Significant Change لازم يعمل **Scope Review**.

## 12.11 — الـ Policy Review (12.1.x)
- ✅ الـ Policy لازم تتراجع **كل 12 شهر** على الأقل.
- المحاضر قال: الـ Policy Review بيتعمل من الـ Business Owner والـ IT Security.

## 12.12 — مراجعة سريعة
1. Policy مكتوبة، موافق عليها، ومعروفة، ومتراجعة سنوياً.
2. TRA لكل Requirement مرنة.
3. Executive accountability + Charter.
4. Scope موثق ومتراجع كل سنة.
5. Awareness Training: Induction + سنوي + Acknowledgment.
6. TPSP: List + Agreement + AOC + Due Diligence + Annual review.
7. IR Plan موثق ومختبر سنوياً.
8. Change Management: Justification → Approval → Test → Implement → Rollback → Document.

## 12.13 — تفاصيل من تسجيل PaymentPage_Inventory_Security_Policy_AUP_CISO_TRA  [PCI_Recording_PaymentPage_Inventory_Security_Policy_AUP_CISO_TRA]
- ✅ **6.4.3 / 11.6.1 (Payment Page)**: الـ Payment Page لازم يكون ليها **Inventory** (داخل الـ Asset Inventory) وتتراجع الـ Scripts، ولازم يبقى فيها **Change/Tamper detection** يتراجع **Weekly** على الأقل (أو Periodic حسب TRA موثق).
- المحاضر قال: الـ Payment Page لازم تشتغل **HTTPS** بس، مش HTTP.
- ✅ **12.1.1 Information Security Policy**: لازم تتراجع **مرة في السنة** على الأقل، ولازم تتحدث كلما حصل تغيير. أي Policy بتتغير لازم يتعمل لها **Re-approval**.
- ✅ **12.1.2 / 12.4.1 — Responsibility**: الـ Information Security Responsibility لازم يتحدد **رسمياً** لـ **CISO** (Chief Information Security Officer) في الـ Policy، ويتحدد دور كل واحد: CISO، Head of IT، Analyst، Pentester، Junior.
- ✅ **12.2 — Acceptable Use Policy (AUP)**: لازم تبين الاستخدام المسموح للـ Technology: الأجهزة (Laptops، Servers)، الـ Software المعتمد، والـ Licenses، والـ Approval لأي Software جديد.
  - المحاضر مثال: "لو هتنزل AutoCAD على لابتوب الشركة، لازم يبقى عندك Approval".
  - ✅ الـ **Approved Software List** لازم يتراجع.
- ✅ **12.3.1 — Targeted Risk Analysis (TRA)**: لكل Requirement فيها Frequency مرن أو Customized Approach، لازم يتعمل TRA موثق يشمل:
  1. **تحديد الـ Asset** اللي بيتحمي.
  2. **تحديد الـ Threat** (التهديد).
  3. **تحديد الـ Vulnerability** أو العوامل اللي بتزود الـ Likelihood والـ Impact.
  4. **تحليل النتيجة** (Risk Rating).
  - ✅ **Review للـ TRA كل 12 شهر** عشان يتأكد إنها لسه صح.
  - ✅ الـ TRA لازم يتعمل **لكل Requirement** فيها Customized Approach.
- ⚠ المحاضر قال: "الـ Monitoring بالـ Weekly أو Periodic بناءً على TRA" — ده بيتكرر في الـ Requirements (11.5.2، 11.6.1).
