# PCI DSS — Requirement 1: أمن الشبكات (Network Security Controls) — شرح مفصل

> **المصادر:** تسجيلات Requirement 1 (`PCI_Recording_Network_Req1`، `PCI_Recording_Req1_Architecture_DMZ_Firewall_Review_FTP_Wireless_Quorum`، `PCI_Recording_NSC_DenyAll_Wireless`، `PCI_Recording_DualIP`، `PCI_Recording_DualHomed_BYOD`، `PCI_Recording_NetFlow_Approaches`، `PCI_Recording_Segmentation_PentestVLAN_Timeouts_Sampling_Activities`). التفريغ آلي وفيه أخطاء.
> **الأسلوب:** "المحاضر قال" = كلام المحاضر مرتب. "معناه بالظبط" = شرح كل مصطلح. ⚠ = محتاج تأكيد أو التفريغ فيه غلط. ✅ = الرقم/النص اتأكد من نص PCI DSS v4.0.1. الاختصارات في `01_Glossary_الاختصارات.md`.

---

## 1.1 — المقدمة: ليه الـ Requirement 1 أصلًا؟

### المحاضر قال
- البي سي اي ليها **12 Requirement**. كل Requirement بيتكلم عن حاجة في الأمان.
- الـ Requirement 1 بيتكلم عن **الشبكة**: إزاي الشبكة مبنية وإزاي بتتحكم في الترافيك.
- المحاضر بدأ بالقول إن أول حاجة لازم تتأكد منها: إن **السياسات والإجراءات (Policies & Procedures)** للبنك متغطية للـ Requirement 1، وبعدين تبدأ تتكلم عن التنفيذ.
- المحاضر قال: الـ Requirement 1 بيطلب منك تعمل **Secure Network Architecture** (معمارية شبكة آمنة). يعني: مفيش اتصال مباشر من الإنترنت لقاعدة البيانات.
- المحاضر ذكر إن في شركات بتقدم خدمة اسمها **Security Architecture Review** (مراجعة معمارية الأمان)، وده بيقيّم الـ Design بتاع البنك.

### معناه بالظبط
- **Network Security Controls (NSC)**: أي جهاز أو برنامج بيتحكم في الترافيك على الشبكة: Firewall، Router، Switch، WAF، Wireless Controller. ✅ في نص المعيار، NSC هو المصطلح الرسمي.
- **Secure Architecture**: التصميم اللي بيقلل سطح الهجوم. الإنترنت → DMZ → Firewall → الشبكة الداخلية → الداتابيز.
- **Direct connection من الإنترنت لقاعدة البيانات**: ده Violation لـ 1.4.4 (مكونات تخزين الداتا مش متوصلة مباشرة بالـ Untrusted network) ✅.

---

## 1.2 — شكل الشبكة (Network Diagram) والـ Zones

### المحاضر قال
- أي Network Diagram بيتقسم لـ **Zones** (مناطق): Server Farm، Application Farm، Database Farm، وكل Zone ليه IP Range.
- المحاضر مثال: قاعدة البيانات على `10.10.10.0/24`، والتطبيق على `10.10.11.0/24`، والسيرفر على `10.10.12.0/24`.
- **/24** = 254 جهاز (من 1 لـ 254).
- المحاضر قال: مفيش مشكلة إن الـ Zone يكون فيها أكتر من /24، المهم **التحكم** في الاتصال بين الـ Zones (Firewall Rules).
- المحاضر قال: "الـ Segmentation" (التقسيم) بيتعمل على الـ Firewall، وهيتشرح بالتفصيل في Requirement 1.3.

### معناه بالظبط
- **Zone**: مجموعة أجهزة ليها نفس مستوى الثقة والوظيفة.
- **Subnet / CIDR (/24)**: طريقة كتابة عدد الـ IPs. /24 = 256 عنوان، والـ 254 منهم للأجهزة.
- **Segmentation (التقسيم)**: عزل شبكة عن شبكة بـ Firewall أو VLAN أو ACL. ✅ بيقلل الـ Scope.

---

## 1.3 — مكونات الشبكة اللي المحاضر شرحها (من أول الإنترنت لحد الداتا)

### المحاضر قال (التسلسل كما شرحه)
1. **الإنترنت** (Untrusted).
2. **Router** (الراوتر): بيوصّل الشبكة بالإنترنت. بيعمل **NAT**: الـ IP العام (Public) بيتحول لـ IP خاص (Private) جوه الشبكة.
3. **Firewall** (الفايروول): بيفلتر الترافيك (مين يكلم مين، على أي Port).
4. **IPS / IDS**: على الـ Perimeter (الحدود). المحاضر قال: "لازم يكون على كل Segment" يعني في كل Zone.
5. **WAF** (Web Application Firewall): للتطبيقات اللي على الويب. الترافيك بيعدي على الـ WAF قبل ما يوصل للتطبيق.
6. **Core Switch** (السويتش الأساسي): بيوزّع على الـ Switches التانية في الـ Zone. المحاضر قال إنه **Layer 3** (يقدر يعمل Routing).
7. **Leaf / Access Switch**: السويتش اللي بتتوصل بيه السيرفرات.
8. **Load Balancer** (موزع الأحمال): بيوزّع الطلبات بين سيرفرات متعددة.
9. **Middleware** (ميدل وير): طبقة وسيطة بتترجم بين تطبيقات بلغات مختلفة (Java ↔ Language تانية).
10. **Database** (الداتابيز): في أقصى الداخل.

### معناه بالظبط
- **Router**: بيتكلم بـ IP routing. ✅ NAT بيخفي الـ IP الداخلي (1.4.5).
- **Firewall**: بيقرر Allow/Deny حسب (Source, Destination, Port, Protocol).
- **IPS vs IDS**: IDS بيكشف وبيبلّغ. IPS بيكشف **ويوقف**. المحاضر قال إن الاتنين على الـ Perimeter.
- **WAF**: بيفهم HTTP ويقدر يوقف SQL Injection وXSS (الهجمات على التطبيق). ✅ مطلوب في 6.4.1 للتطبيقات الـ Public.
- **Layer 2 vs Layer 3 switch**: Layer 2 بيعمل switching بالـ MAC. Layer 3 بيعمل routing بالـ IP. المحاضر قال إن Layer 3 "زي الراوتر".
- **Load Balancer**: بيوزع الترافيك. ⚠ المحاضر قال "Round Robin" و"Least Connection" كطرق توزيع.
- **Middleware**: برنامج بيسهّل التواصل بين التطبيقات (زي MQ — Message Queue).

---

## 1.4 — الـ Firewall Rules (قواعد الجدار الناري)

### المحاضر قال
- كل Rule لازم يكون ليه **Justification** (تبرير): ليه الرول دي موجودة؟ ومين محتاجها؟
- كل Rule لازم يبقى فيه: **Source** (المصدر)، **Destination** (الوجهة)، **Port** (البورت)، **Protocol**.
- **Deny All Policy** (سياسة المنع الكامل): الـ Firewall يبدأ بـ Deny لكل حاجة، وبعدين نفتح اللي محتاجينه بس.
- المحاضر قال: الـ Rules دي **بتتراجع كل 6 شهور** (Review).
- **ما يجوز** وجود الـ Rules دي:
  - **Unnecessary rules** (رولز مش محتاجة).
  - **Any-to-Any**: Source = any، Destination = any، Port = any. المحاضر قال: "يعني إنت ما عندكش Firewall أصلًا".
  - **Clear-text services** (خدمات بتبعت الداتا بدون تشفير): زي Telnet، HTTP، FTP عادي.

### مثال المحاضر (FTP port 21)
- الرول: Source = Switch، Destination = Visa، Port = 21 (FTP).
- المحاضر قال: "بص للرول دي، للوهلة الأولى ده Bad، بس أنا كـ Auditor مش هقول Bad غير لما أفحص أكتر".
- الأسئلة اللي لازم تتسأل:
  1. **Justified؟** هل فيه تبرير موثق؟
  2. **Clear-text؟** هل الـ FTP ده مشفر (FTPS) ولا عادي؟
- المحاضر قال: Visa بتشتغل بـ **FTPS** (FTP over TLS): نفس الـ Port 21 بس فيه **Certificate** و TLS. ⚠ المحاضر قال إن الكلام ده مش واضح في التفريغ؛ محتاج تأكيد من Visa spec.
- **الخلاصة:** الـ Port وحده مش بيحدد إذا كان clear-text؛ البروتوكول اللي فوقه هو اللي بيحدد.

### معناه بالظبط
- **FTP**: بروتوكول نقل ملفات. ✅ الـ 1.2.5 بيقول إن الـ insecure services (زي Telnet و FTP) لازم يتبرروا.
- **FTPS / TLS**: FTP مع تشفير. ✅ الـ TLS 1.2 أو أعلى.
- **Justification**: سبب مكتوب ومعتمد من Business owner.

---

## 1.5 — Requirement 1.2 و 1.2.7 (المراجعة كل 6 شهور)

### المحاضر قال
- الـ Requirement بيقول إن **Configurations** للـ NSCs **بتتراجع مرة كل 6 شهور على الأقل**، عشان تتأكد إنها لسه صح.
- المحاضر شرح **Ruleset review**: بتشيل الـ Rules اللي مش محتاجة، وبتتأكد إن كل Rule ليها تبرير، وبتتأكد إن مفيش Any-to-Any.
- المحاضر قال: "لو عملت Review في شهر 1، المرة الجاية في شهر 7".
- **Compliance تاريخي**: الـ Review لازم يتعمل بشكل مستمر، مش مرة واحدة.

### معناه بالظبط
- **Review (المراجعة)**: مراجعة للـ Configuration + توثيق النتيجة.
- ✅ **1.2.7**: "Configurations of NSCs are reviewed at least once every six months" (من نص المعيار).
- ✅ **1.2.2**: أي تغيير على الـ Network أو الـ NSC لازم يتعمل له Change Control.
- ✅ **1.2.3 / 1.2.4**: Network Diagram و Data-flow Diagram لازم يتحدثوا.
- ✅ **1.2.5**: كل Service/Protocol/Port مسموح لازم يتعرف ويتبرر ويتوافق عليه.
- ✅ **1.2.6**: الـ Security Features لكل Service لازم تتعرف.
- ✅ **1.2.8**: ملفات الـ Configuration لازم تتحمي وتكون مطابقة للـ Active Configuration.

---

## 1.6 — Wireless (الشبكات اللاسلكية)  [من `NSC_DenyAll_Wireless`]

### المحاضر قال
- الـ Wireless لازم يتعمل له **NSC** منفصل: Firewall مخصص (Dedicated)، عشان الـ Wireless ما يوصلش للـ CDE مباشرة.
- **الـ Wireless Traffic لـ CDE: Deny by default** (ممنوع إلا لو فيه Business need).
- المحاضر شرح: "الـ Access Point نفسه بيتحكم فيه Wireless Controller، ولازم الـ Controller ده يكون تحت Firewall".
- المحاضر قال: "في بنوك عندها Wireless، وفي بنوك مفيهاش. لو عندها، لازم تبقى segmented".
- المحاضر قال: الـ Wireless ممكن يبقى وصلة للـ CDE، فعشان كده لازم يتعمله **Firewall مخصص**.

### معناه بالظبط
- ✅ **1.3.3**: NSC لازم يكون موجود بين **كل** Wireless network والـ CDE، حتى لو الـ Wireless مش CDE نفسه. الـ Traffic من Wireless للـ CDE **Denied by default**.
- **Access Point (AP)**: الجهاز اللي بيعمل شبكة Wi-Fi.
- **Wireless Controller**: الجهاز اللي بيدير كل الـ APs.
- **Rogue AP**: AP مش مصرح بيه. ⚠ ده موضوع في Requirement 11 (Wireless scan).

---

## 1.7 — Deny All و Default Deny

### المحاضر قال
- الـ Firewall بيشتغل بـ **Deny All** الأول، وبعد كده بتفتح حسب الحاجة.
- المحاضر شرح: الـ **Category-based blocking** (حجب المواقع حسب التصنيف) بيتحدّث دوريًا من الـ Vendor، ولازم الـ Firewall يتحدث معاه.
- **Outbound**: نفس الفكرة بس من الداخل للخارج. المحاضر قال: "انا وأنا خارج ما بخرجش كل حاجة؛ بخرج النيسيسري ترافيك بس".

### معناه بالظبط
- ✅ **1.3.1** (Inbound للـ CDE): مسموح بالضروري بس، والباقي Denied صراحةً.
- ✅ **1.3.2** (Outbound من الـ CDE): نفس الفكرة.
- **Default Deny**: أي حاجة مش مكتوبة في الـ Rule → Deny.

---

## 1.8 — Trusted vs Untrusted (الثقة)

### المحاضر قال
- **Trusted Network**: الشبكة الداخلية اللي البنك متحكم فيها بالكامل.
- **Untrusted Network**: الإنترنت، الشبكات الخارجية، الـ Wi-Fi العام.
- المحاضر شرح: "الموظف اللي جاي يشتغل من البيت (Remote) بيكون **Untrusted** لحد ما يتعمله VPN ويتعمله Authentication، وبعدين يبقى Trusted جزئيًا".
- المحاضر قال: "الجهاز اللي متوصل بالإنترنت وبالـ CDE في نفس الوقت (Dual-homed) لازم يبقى عليه حماية إضافية".

### معناه بالظبط
- ✅ **1.4.1**: NSCs لازم تكون بين Trusted وUntrusted.
- ✅ **1.4.2**: الـ Inbound من Untrusted للـ Trusted: مسموح بس للـ Services اللي ليها Business reason.
- ✅ **1.4.3**: **Anti-spoofing**: منع الـ IP المزيف (الـ packet اللي بيدعي إنه من IP داخلي وهو جاي من بره).
- ✅ **1.4.4**: مكونات تخزين الداتا (زي الداتابيز) **مش متوصلة مباشرة** بالـ Untrusted.
- ✅ **1.4.5**: الـ IP الداخلي **ممنوع يتكشف** للـ Untrusted (زي NAT بيخفيه).

---

## 1.9 — Dual-homed Devices و BYOD  [من `DualHomed_BYOD`]

### المحاضر قال
- الـ **Dual-homed** = جهاز متوصل بالإنترنت وبالـ CDE في نفس الوقت (زي لابتوب موظف).
- المحاضر شرح مثال: الموظف بيتفرج على يوتيوب على اللابتوب بتاعه في الشبكة، ويوم الصبح يتصل بالسيستمز الداخلية. ده **Risk**: فيروس من الإنترنت ممكن يدخل الشبكة الداخلية.
- المحاضر قال: الـ "BYOD" (Bring Your Own Device = جهازك الشخصي) محتاج كنترولات إضافية.
- **الكنترولات المطلوبة (من كلام المحاضر):**
  - **IPS و IDS**.
  - **Anti-malware / Ransomware prevention**.
  - **DDoS prevention**.
  - **Personal Firewall** على الجهاز نفسه.
- المحاضر قال: الحل الأسلم إن الجهاز يتوصل بـ **Jump Server** (سيرفر وسيط)، مش مباشرة بالـ CDE.

### معناه بالظبط
- ✅ **1.5.1**: Security controls لازم تتطبق على أي جهاز (شركة أو موظف) متوصل بـ Untrusted وبـ CDE في نفس الوقت.
- **Jump Server (Bastion)**: سيرفر وسيط بيتوصل منه الموظف بعد Authentication قوي، ومنه يوصل للـ CDE.
- **Ransomware**: برنامج خبيث بيشفّر الملفات ويطلب فدية.
- **DDoS**: هجوم بيغرق السيرفر بطلبات.

---

## 1.10 — Segmentation (التقسيم) و Scope  [من `Segmentation_PentestVLAN_Timeouts`]

### المحاضر قال
- الـ **CDE** (البيئة اللي فيها داتا الكارت) = الـ Scope. كل حاجة تحته بتتطبق عليها الـ Requirements.
- الـ **Out-of-scope** = حاجات مالهاش علاقة بالـ CDE.
- **Segmentation** = فصل الـ CDE عن الباقي بـ Firewall/VLAN، وده بيقلل الـ Scope.
- المحاضر شرح إن الـ Assessor بيعمل **Penetration Test** من الـ Out-of-scope ناحية الـ CDE، عشان يتأكد إن الفصل شغال.
- **Port scan timeout**: لو الـ Scan مش بيرد (Timeout)، ده ممكن يعني الـ Port **Filtered** (الفايروول بيقفله). لكن لازم يتأكد مع فريق الشبكة، لأن Timeout ممكن يبقى مشكلة شبكة مش segmentation.
- **Sampling** (أخذ عينة): المحاضر قال: "لو عندك 10 segments، خد 5؛ لو 20، خد 4 أو 5. الـ Risk يزيد = الـ Sample يزيد". ⚠ الأرقام دي من المحاضر، مش من المعيار.
- المحاضر قال: "**Segmentation report مش Mandatory**، ده Policy مش Requirement". ⚠ محتاج تأكيد.

### معناه بالظبط
- **Scope**: كل Asset بيخزن أو بيعالج أو بينقل داتا الكارت، أو متوصل بيه بدون فصل كافٍ.
- ✅ **11.4.5**: لو فيه Segmentation، لازم Penetration Test عليه **كل 12 شهر وبعد أي تغيير**.
- **Connected-to**: متوصل بالـ CDE بدون فصل = Scope.
- **Penetration test من Out-of-scope للـ CDE**: ده الاختبار اللي بيثبت إن الفصل شغال.

---

## 1.11 — الـ Activities (الأنشطة الـ 7 اللي المحاضر ذكرها)  [من `Segmentation_PentestVLAN`]

### المحاضر قال
1. **Wireless Scan** (فحص الـ Wi-Fi).
2. **Internal Network Penetration Test**.
3. **External Network Penetration Test**.
4. **Internal Vulnerability Scan**.
5. **External Vulnerability Scan** (ASV).
6. **Segmentation Penetration Test**.
7. **Application Penetration Test**.

### معناه بالظبط
- **Vulnerability Scan**: أداة بتفحص وتطلع قايمة نقاط الضعف. ما بتستغلهاش.
- **Penetration Test (Pentest)**: إنسان بيحاول يستغل نقاط الضعف ويثبت إنها بتأثر.
- **ASV (Approved Scanning Vendor)**: شركة معتمدة من PCI بتعمل الـ External Scan.
- **Frequency** (تكرار): Internal Scan كل 3 شهور، External ASV كل 3 شهور، Pentest كل سنة (ومرتين للـ Service Provider).

---

## 1.12 — Compensating Control و Vulnerabilities اللي مش قادر تحلها

### المحاضر قال
- لو فيه **Vulnerability** مش قادر تعمل لها Fix (زي جهاز **End of Life** انتهى دعمه)، المحاضر قال إن الحل هو **Compensating Control**:
  1. **Restrict Access**: قيّد الوصول للجهاز.
  2. **Limit Path**: قلّل المسارات اللي توصل للجهاز.
- لازم كمان: **Targeted Risk Analysis** (تحليل مخاطر موجه)، و**Risk Acceptance Memo** للـ Board (توقيع الإدارة العليا).
- ⚠ المحاضر قال إن الـ Risk Analysis لازم يعمله QSA أو Consultant. ده تفسير المحاضر؛ المسؤولية بتاعة الـ Entity نفسها.

### معناه بالظبط
- **Compensating Control**: بديل مؤقت لما المعيار مش ممكن يتطبق. لازم يتوثق في **CCW** (Compensating Control Worksheet).
- **Risk Acceptance**: الإدارة العليا بتوافق إنها تتحمل الخطر، وده بيتوثق في Memo أو Minutes.
- **End of Life (EOL)**: الـ Vendor وقف الدعم والـ Patches.

---

## 1.13 — Requirement 1 بالتفصيل: ملخص المحاضرة

| الموضوع | المحاضر قال | المعيار (✅) |
|---|---|---|
| السياسات | لازم تتكتب وتتحدث | 1.1.1 |
| Network Diagram | لازم دقيق ومحدث | 1.2.3 |
| Data-flow Diagram | لازم دقيق ومحدث | 1.2.4 |
| Services مسموحة | كل Service ليه تبرير | 1.2.5 |
| Review للـ Rules | كل 6 شهور | 1.2.7 |
| Inbound/Outbound للـ CDE | Deny by default | 1.3.1 / 1.3.2 |
| Wireless | NSC منفصل، Deny by default للـ CDE | 1.3.3 |
| Trusted/Untrusted | NSC بينهم | 1.4.1 |
| الداتا مش مكشوفة | لا اتصال مباشر من الإنترنت | 1.4.4 |
| Dual-homed/BYOD | كنترولات إضافية | 1.5.1 |
| Segmentation Test | كل 12 شهر وبعد أي تغيير | 11.4.5 |

---

## 1.14 — الأسئلة اللي المحاضر طرحها كتمرين للطلبة (ملخص)
- ليه الـ FTP على port 21 مش دايمًا Bad؟ (الإجابة: بيعتمد على إذا كان مشفر وعليه تبرير).
- الـ Port Scan Timeout معناه إيه؟ (الإجابة: Filtered ولكن لازم يتأكد).
- ليه الـ Deny-All الأول؟ (الإجابة: عشان الأمان بيبدأ من المنع).

---

## 1.15 — ملاحظات المراجعة (للـ Assessor)
- اسأل عن الـ **Network Diagram**: هل هو Approved؟ هل هو Updated؟ هل بيطابق الواقع؟
- اسأل عن الـ **Firewall Rules**: مين عمل Justification؟ وإمتى آخر Review؟
- اتأكد من الـ **Wireless**: هل فيه Firewall مخصص؟
- اتأكد من الـ **Dual-homed**: هل فيه Controls إضافية؟

---

> **الخطوة الجاية:** نكمل Requirement 1 (الشرح الكامل للـ Architecture والـ Dual IP)، وبعدها Requirement 2 بالترتيب، وفي الآخر السلايدات.
