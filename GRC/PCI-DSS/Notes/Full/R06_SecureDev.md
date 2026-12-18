# R06 — Requirement 6: تطوير وصيانة أنظمة وبرامج آمنة

> ⚠ = محتاج تأكيد أو التفريغ فيه غلط محتمل. ✅ = متراجع في PCI DSS v4.0.1 (أرقام الـ IDs اتراجعت في الفهرس: 6.2.1، 6.3.1، 6.3.3، 6.4.1، 6.4.3، 6.5.1).
> المصادر: Req6_Start_Bespoke_Custom_OffTheShelf ✅ (جزء)، Req6_Environments_Separation_TestData ✅، AppOwner_WAF ✅ (جزء)، Req6_Vuln_Risk_PublicFacing_WAF ✅ (جزء). لسه: Req6_Secure_Dev_Training_Review، Req6_WAF_Learning_Superseded_PaymentScripts_Change، Authenticated_vs_Unauthenticated_Scans_Pentest_ASV، Pentest_Methodology_ServiceProvider_Frequency_ChangeDetection_Tamper، Req6 Change (في جروب الكروت/Assessment).

## 6.1 — أنواع البرمجيات (Bespoke / Custom / Off-the-shelf)  [Req6_Start]
- ✅ **6.2.1**: الـ Bespoke و Custom Software لازم يتطور بناءً على **Software Development Requirements** (متوثقة)، ومتطابقة مع الـ Security Standards.
- المحاضر قال إن فيه 3 أنواع:
  1. **In-house / Developed In-house**: الـ Entity بتطور البرنامج بنفسها من الصفر (المحاضر سماه "Development House").
  2. **Bespoke (مخصص)**: برنامج جاهز بيتطلب تعديل بسيط من Vendor (زي SAP ولكن بتعديلات).
  3. **Custom / Off-the-shelf (جاهز)**: برنامج جاهز من Vendor بدون تعديل (زي WhatsApp).
- المحاضر قال: الفرق في المسؤولية؛ الـ Off-the-shelf الـ Vendor مسؤول عن الـ Code، والـ Entity مسؤولة عن الـ Configuration والـ Patching.
- ⚠ المحاضر قال: "الـ Custom بيتعمله Configuration، و Bespoke بيتعمله Development". ده مختلف عن التعريف الرسمي؛ محتاج تأكيد من الـ Glossary.

## 6.2 — Environments (Development / Testing / Production) ✅  [Req6_Environments_Separation_TestData]
- **الـ Environments الثلاثة**:
  - **Development / Test Environment**: بيتعمل فيه التطوير والتجربة. ممكن يكون فيه **Dummy Data**، ومش لازم يكون فيه كنترولز أمنية صارمة.
  - **Pre-Production / Staging**: نسخة مطابقة للـ Production (نفس الـ Version)، بتتعمل فيها الاختبارات قبل الإطلاق.
  - **Production (الإنتاج)**: البيئة الحية اللي فيها **Live Card Data**. لازم تكون محمية بكل الكنترولز.
- ✅ **Separation of Duties (فصل الواجبات)**: 
  - الـ **Developer** بيكتب الكود ويتست.
  - الـ **Application Owner** (Business) هو اللي بيوافق على الـ Release والتشغيل.
  - الـ Developer **مش** بيكون ليه Access للـ Production.
- ✅ **Separation of Data**: الـ Live Data (PAN، رقم الكارت الحقيقي) **ممنوع** يتعمل له Copy في الـ Test/Dev Environment. والـ Test Data لازم يكون **Dummy** أو **Anonymized**.
- ✅ **Separation of Accounts**: ممنوع يكون فيه Test Accounts على الـ Production.
- المحاضر قال: الـ Firewall (Production) ممنوع يتشارك مع Test؛ ولازم الـ Test يبقى Segregated.
- ✅ **Release Management**: أي Code لازم يتعدى من Dev → Test → Staging → Production بـ Change Management.

## 6.3 — Vulnerability Management (6.3.1 و 6.3.3)  [Req6_Vuln_Risk, AppOwner_WAF]
- ✅ **6.3.1**: الـ Vulnerabilities لازم تتعرف وتتصنف بـ **Risk Ranking** (Critical، High، Medium، Low).
  - المحاضر قال: الـ Risk Ranking بيتعمل بـ **CVSS + Asset Position** (موقع الـ Asset) — ⚠ الـ CVSS وحده مش كفاية.
- ✅ **6.3.3**: الـ Patches الخاصة بالـ Critical و High لازم تتركب **خلال شهر** من الإصدار (Within one month of release).
- المحاضر قال: الـ Patch الـ Medium/Low ممكن يتعمل لها Target Time Frame حسب الـ TRA (3 شهور، 6 شهور، سنة).
- ✅ **Documentation**: كل Patch لازم يتوثق (Patch Log).

## 6.4 — Web Applications و WAF (6.4.1 و 6.4.2)  [Req6_Vuln_Risk_PublicFacing_WAF، AppOwner_WAF]
- ✅ **6.4.1**: الـ **Public-facing Web Applications** لازم يتحمي من الـ Attacks المعروفة (زي XSS، SQL Injection) إما بـ:
  - **WAF (Web Application Firewall)**: بيقف الـ Attacks قبل ما توصل للـ App.
  - أو **Code Review** للـ Application.
- المحاضر شرح الـ WAF بمثال: الـ WAF بيقف الـ Requests اللي فيها كود خبيث قبل ما توصل للسيرفر.
- المحاضر قال: الـ WAF **لازم يتراجع** (Rules) كل فترة زي الـ Firewall، وده مربوط بالـ Application Owner.
- المحاضر شرح **الـ Application Owner** (صاحب التطبيق): هو المسؤول عن الـ Application، زي مسؤول الـ Mobile Banking؛ هو اللي بيحدد الـ Rules والـ Configurations، والـ IT بيطبقها.
- ✅ **6.4.2**: الـ WAF لازم يتعمله Monitoring وبيكون Active طول الوقت.
- ⚠ المحاضر قال إن الـ WAF بيتعمله **Learning Mode** في الأول، وبعدين **Blocking Mode** (تفاصيل في تسجيل Req6_WAF_Learning).

## 6.4 (شرح) — Cross-site Scripting (XSS) كمثال على هجمات الـ Web (شرح المحاضر، مش رقم معين)
- المحاضر شرح **Cross-site Scripting (XSS)**: الـ Attacker بيحط كود JavaScript في الـ Input؛ الـ Website بيعرضه للمستخدم التاني؛ الـ Browser بينفذه.
- المحاضر شرح إن الـ **Cross-site** = عملية بين موقعين (الـ Site A بيتكلم مع الـ Site B بسبب Trust غلط).
- ⚠ المحاضر قال إن الـ Attack ده "بيخلي الـ Link يروح لموقع تاني": ده مثال تبسيطي، والـ XSS الحقيقي بيكون في الـ Input والـ Output.

## 6.6 — Pentest و Scans للـ Web (من Req6_Vuln_Risk)
- المحاضر قال: الـ Scan لازم يشمل **OWASP Top 10**.
- المحاضر قال: الـ Pentester لازم يكون **Qualified** وعنده Certification (زي CISA أو OSCP ⚠).
- ✅ لازم يكون فيه **Vulnerability Scan** (داخلي وخارجي) للـ Web Apps.

## 6.7 — Change Management للـ Applications (6.5.1)  [من التسجيلات]
- ✅ كل Change (Major أو Minor) لازم يتوثق، ويتعمله Impact Analysis على الـ PCI DSS Scope.
- ⚠ (من معرفة عامة، مش من التسجيل) الـ Major Change محتاج Approval من مجلس تغييرات، والـ Minor بموافقة مديره ويتوثق.
- ⚠ **6.5.2**: بعد أي تغيير كبير لازم يتأكد إن كل الـ Requirements المطبقة لسه شغالة (المحاضر قال إن الـ Impact والـ Testing والـ Roll-back لازم يتوثقوا؛ محتاج تأكيد الصياغة من الـ PDF).

## 6.8 — Payment Page و Scripts (6.4.3)  [من PaymentPage_Inventory — لسه]
- ✅ **6.4.3**: كل Scripts على الـ Payment Page لازم يتعمل لها **Inventory** ومراجعة وتصديق (Authorization) وتسجيل Integrity.
- (هيتكتب بالتفصيل بعد قراءة تسجيل PaymentPage_Inventory.)

## 6.9 — Application-owner Role (من AppOwner_WAF)
- الـ **Application Owner** مسؤول عن: تحديث بيانات الـ Users، التغييرات، الـ Configuration، المراجعات، والـ WAF Rules.
- المحاضر قال: لو الـ Application Owner مش بيعمل كده، الـ Application بيبقى **Exposed** (مكشوف).
- ⚠ المحاضر سأل سؤال مفتوح: "ليه ما اكتفيتش بـ Firewall؟" ومفيش إجابة واضحة في التفريغ؛ الإجابة المعيارية: الـ Firewall بيشتغل على الـ Network Layer، والـ WAF بيشتغل على الـ Application Layer (HTTP/S)، والاتنين مكملين.

## 6.10 — Third-party Components (من Req6_Start)
- الـ Third-party Software (زي WhatsApp أو SAP) لازم يتعمله **Patch Management** حسب الـ Vendor، وهو مسؤولية الـ Entity بالتعاون مع الـ Vendor.

## 6.11 — مراجعة سريعة (مبدئي)
1. Dev/Test/Prod منفصلين؛ Live Data ممنوع في Test؛ Separation of Duties.
2. Patches: Critical/High خلال شهر؛ باقي حسب TRA.
3. Public Web Apps: WAF أو Code Review؛ الـ WAF Rules بتتراجع.
4. Change Management موثق، Major عليه CAB.
5. Application Owner مسؤول عن الـ WAF وال Configuration.
6. ⚠ Scripts على الـ Payment Page: Inventory + Integrity (6.4.3).

## 6.12 — Secure Development Training و Code Review  [PCI_Recording_Req6_Secure_Dev_Training_Review]
- ✅ **6.2.1 (Secure Software Development)**: الـ Bespoke و Custom Software لازم يتطور بـ **Industry Standards** (زي OWASP) وبـ Security Requirements موثقة. المحاضر قال: "الـ Hardening Standard للـ Development" زي الـ Hardening للـ System.
- ✅ **Secure Coding**: الـ Code لازم يستخدم **Strong Encryption** (Accepted Algorithms)، و**Authentication & Logging** متسقين مع PCI (مثلاً ممنوع Generate application بدون Username/Password).
- ✅ **Security at every stage**: لازم يتدمج الـ Security في كل مرحلة من مراحل التطوير (Requirements → Design → Code → Test → Release).
- ✅ **Code Review**: الـ Source Code لازم يتراجع (Source Code Review) قبل الـ Release؛ ده مختلف عن **Quality Review** (اللي بيتأكد إن الـ Function شغال) — **Secure Code Review** بيتأكد إن الـ Code آمن.
- ✅ **Developer Training**: الـ Developers اللي بيشتغلوا على Bespoke و Custom Software لازم يتدربوا **كل 12 شهر** على Secure Development (مرتبط باللغة اللي بيشتغلوا بيها، Java مثلاً).
- ✅ **Security Testing Tools**: الـ Developer لازم يعرف يستخدم أدوات الـ Vulnerability Scanning (زي Nessus أو Burp) على الـ Code.
- المحاضر قال: الـ **Pentest (Penetration Test)** وال**Code Review** مش نفس الحاجة؛ الـ Code Review بيتعمل على الـ Source، والـ Pentest بيتعمل على الـ Running application.
- المحاضر قال: ممكن الـ Code Review أو Pentest يتعمل من **Third-party (Outsource)** والـ Entity بتراجع الـ Report.
- ⚠ المحاضر قال إن الـ Pentest Report لازم يتراجع "الـ Scope والـ Methodology والـ Date" ومش بس النتيجة.
- ✅ **Software Images**: الـ Image بتاعة الـ Application بعد الـ Build لازم تتخزن بشكل آمن (Encrypted Repository).

## 6.13 — Payment Page Scripts و Script Inventory (6.4.3)  [من WAF_Learning_Superseded_PaymentScripts_Change]
- ✅ **6.4.3**: كل الـ **Scripts** اللي بتتحمل في صفحة الدفع (Payment Page) لازم:
  1. تتعمل لها **Inventory** (قايمة بكل Script وفين).
  2. تتأكد إنها **Authorized** (مصرح بيها).
  3. تتأكد إن الـ **Integrity** بتاعها سليمة (زي Subresource Integrity أو Hash).
- المحاضر شرح الخطر: الـ Script ممكن يتغير ويسرق بيانات الكارت (Magecart-type attack) وده بيحصل بدون ما الـ Customer يلاحظ.
- ✅ الـ Script Inventory لازم يتراجع ويتحدث.
- المحاضر قال: الـ **Payment links** (روابط الدفع) كمان لازم تكون Authorized وMonitored.

## 6.14 — WAF Learning Mode و Blocking Mode (6.4.2)
- ✅ **Learning Mode**: الـ WAF بيتعلم السلوك الطبيعي للتطبيق (شهر أو شهرين) بدون ما يبلوك.
- ✅ **Blocking Mode**: بعد التعلم، بيتحول لـ Blocking ويطبق الـ Rules اللي بتمنع الـ Attacks.
- ✅ **6.4.2 (Automated technical solution)**: الـ WAF لازم يكون **Automated** و**Generates immediate alerts** لأي Attack.
- المحاضر قال: الـ WAF لازم يبقى عنده **Integrity Monitoring** ومتزامن مع الـ SIEM.
- ⚠ **Superseded Requirement** (المحاضر قال): 6.4.1 اتشال وبقى مكانه 6.4.2 بعد **31 مارس 2025** (⚠ محتاج تأكيد التاريخ من المعيار، والمحاضر قال إن الـ Requirement الجديد بيتحط محل القديم). يعني من بعد التاريخ ده، 6.4.2 هو المطلوب.
- ⚠ المحاضر قال إن الـ Requirement المحدد بيتعمل له Applicability بـ "Not Applicable" لو اتبدل.

## 6.15 — Change Management للـ Applications (6.5.1 و 6.5.2)  [من التسجيل]
- ✅ **6.5.1**: كل تغيير في الـ System Components في الـ Production لازم:
  1. يكون ليه **Reason** (سبب) ووصف.
  2. يكون ليه **Security Impact Documentation** (توثيق التأثير الأمني).
  3. يكون ليه **Approval** من مسؤول مخول.
  4. يكون ليه **Testing** قبل الـ Production.
  5. يكون ليه **Rollback Procedure** (طريقة الرجوع).
- ✅ المحاضر قال: "لازم يكون فيه **Test Server** على الأقل في كل Environment".
- ✅ **6.5.x (Bespoke & Custom)**: كل Update لازم يتعمل له Test وتتأكد إنه Compliant مع 6.2.1 (Source code review و Vulnerability scan).

## 6.16 — Pentest و Authenticated vs Unauthenticated Scans  [PCI_Recording_Req6_Authenticated_vs_Unauthenticated] — ⚠ لسه ما اتقرأش (هيتضاف).
