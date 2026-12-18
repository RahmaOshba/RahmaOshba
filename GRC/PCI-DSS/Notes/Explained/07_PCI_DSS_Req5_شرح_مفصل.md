# PCI DSS — Requirement 5: حماية كل الـ Systems من الـ Malware (Protect All Systems from Malware) — شرح مفصل

> **المصادر:** `PCI_Recording_Req4End_Req5Start_AntiMalware`، `PCI_Recording_Req5_ZeroDay_NotAtRisk_Scans`، `PCI_Recording_Req5End_AuditLogs_SIEM_Antiphishing`.
> **الأسلوب:** "المحاضر قال" = كلام المحاضر مرتب. "معناه بالظبط" = شرح المصطلح. ⚠ = محتاج تأكيد أو التفريغ فيه غلط أو المحاضر متناقض. ✅ = متأكد من نص PCI DSS v4.0.1 (أرقام 5.1.1، 5.2.1، 5.2.2، 5.2.3، 5.3.1، 5.3.2، 5.3.3، 5.3.4، 5.4.1 اتأكدت).

---

## 5.1 — المقدمة: الـ Malware هو إيه، وليه الـ Requirement ده مهم؟

### المحاضر قال
- الـ **Malware** (البرامج الخبيثة) بيشمل: الفيروسات، الـ Trojans، الـ Ransomware (برامج الفدية)، الـ Spyware، والـ Keylogger.
- المحاضر قال: الـ Malware بيدخل من **الإيميل** (Phishing attachment)، أو **USB** فيه فيروس، أو **موقع ويب** متصاب، أو **Software** مقرصن.
- المحاضر ضرب مثال: موظف بيتفرج على يوتيوب من لابتوب الشركة، ويحمل ملف فيه فيروس، ويوم الصبح يوصل بالشبكة الداخلية، فالفيروس بيدخل السيرفرات.
- المحاضر قال: "الـ Requirement 5 بيطلب إن كل Component في الـ Scope محمي بـ Anti-malware، ومتحدث، وبيعمل Scan، وبيكون شغال طول الوقت".

### معناه بالظبط
- **Malware**: أي برنامج مصمم يضر بالجهاز أو الداتا أو يسرقها.
- **Ransomware**: برنامج بيشفّر الملفات ويطلب فدية عشان يفكها.
- **Trojan**: برنامج بيبان إنه مفيد وهو في الحقيقة خبيث.
- **Keylogger**: برنامج بيسجل كل حاجة بتكتبها على الكيبورد (ممكن يسرق الباسورد).
- **Spyware**: برنامج بيتجسس على الجهاز ويبعت المعلومات بره.
- **Zero-day**: ثغرة أو فيروس جديد ما اتعرفش عنه حاجة بعد، والـ Vendor لسه ماعملش له Patch أو Signature.

---

## 5.2 — Anti-malware على كل الـ Components (5.2.1)

### المحاضر قال
- الـ Anti-malware **لازم يتنزل على كل System Components**: السيرفرات، الـ Workstations، اللابتوبات، والـ Mobile.
- المحاضر شرح: "الـ Firewall والـ Router والـ Switch مش بيتنزل عليهم Anti-virus، لأنهم أجهزة Network مش Operating System". ⚠ ده تفسير المحاضر؛ المعيار بيقول "all system components" مع استثناءات بتتحدد بـ Periodic evaluation.
- المحاضر قال: "الـ Operating System هو اللي بيتنزل عليه الـ Anti-malware، زي الـ Windows Server والـ Linux والـ Desktop".
- المحاضر قال: "الـ Application servers والـ Database servers كمان لازم تتحمي".

### معناه بالظبط
- ✅ **5.2.1**: "An anti-malware solution(s) is deployed on all system components, except for those system components identified in periodic evaluations per Requirement 5.2.3 that concludes the system component is not at risk from malware."
- **Anti-malware solution**: برنامج بيكشف الفيروسات ويوقفها (زي Kaspersky أو Symantec أو Microsoft Defender).
- **System component**: أي جهاز أو برنامج في الـ Scope (زي الـ Router في الـ CDE، والسيرفر، والـ Workstation).

---

## 5.3 — Components اللي مش At Risk (5.2.3)

### المحاضر قال
- في بعض الأجهزة **مش معرضة للـ Malware** بطبيعتها (Not at risk)، ممكن نستثنيها من الـ Anti-malware، بشرط إن ده **يتقيّم بشكل دوري** ويتوثق.
- المحاضر مثال تاريخي: "زمان الـ Macintosh والـ Linux كانوا Not at risk"، بس دلوقتي بقوا At risk عشان الفيروسات بقت بتستهدفهم.
- المحاضر قال: "لازم يكون فيه **List** موثقة لكل الـ Components اللي Not at risk، وسبب كل واحد".
- المحاضر قال: "الـ Evaluation لازم يتعمل ويتحدث، لأن الـ OS بيتغير".

### معناه بالظبط
- ✅ **5.2.3**: "Any system components that are not at risk for malware are evaluated periodically to include: a documented list of all system components not at risk، documented reasons، and periodic re-evaluation."
- **Periodic evaluation**: تقييم دوري بيتعمل كل فترة (⚠ المحاضر ما حددش الفترة).
- **Not at risk**: الجهاز اللي مش هيتأثر بالـ Malware بسبب طبيعته أو مكانه في الشبكة. لازم يتبرر.

---

## 5.4 — الـ Anti-malware بيعمل إيه؟ (5.2.2)

### المحاضر قال
- الـ Anti-malware لازم يقدر يعمل 3 حاجات:
  1. **Detects** (يكشف) كل أنواع الـ Malware المعروفة.
  2. **Removes / Blocks / Contains** (يشيل / يمنع / يحاصر) كل أنواع الـ Malware المعروفة.
  3. **Logs** (يسجل) الأحداث.
- المحاضر قال: "الـ Anti-malware بيتحدث بـ Signatures (توقيعات) جديدة كل فترة، عشان يعرف الفيروسات الجديدة".

### معناه بالظبط
- ✅ **5.2.2**: "The deployed anti-malware solution(s): detects all known types of malware; removes, blocks, or contains all known types of malware."
- **Signature (التوقيع)**: بصمة للفيروس. الـ Anti-malware بيقارن الملفات بالتوقيعات.
- **Heuristic (التحليل السلوكي)**: الـ Anti-malware بيكتشف الفيروس بالسلوك مش بالتوقيع (مفيد للـ Zero-day).

---

## 5.5 — التحديث (Update) و Scan (5.3.1، 5.3.2، 5.3.3)

### المحاضر قال
- **التحديث**: الـ Anti-malware لازم يتحدث **يومياً على الأقل** (Automatic updates). المحاضر قال: "مرتين أو ثلاثة في اليوم، أو كل ساعتين، حسب الـ Vendor".
- المحاضر شرح إن الـ **Anti-virus Console** بيحمل التحديثات من الـ Vendor، وبيوزعها على الـ Agents على كل الأجهزة.
- **Scan**: المحاضر قال: "لازم يكون فيه Periodic scan (فحص دوري) و Real-time scan (فحص لحظي)".
  - **Full scan**: بيفحص كل الملفات (بيطول).
  - **Quick scan**: بيفحص الأماكن المعرضة (أسرع).
  - **Real-time**: بيفحص الملف وقت ما يتفتح أو يتعدل.
- المحاضر قال: "الـ Periodic scan بيتحدد بالـ **Targeted risk analysis** (TRA) بتاع الـ Entity".
- **Removable media (USB، Hard disk خارجي)**: المحاضر قال: "لازم الـ Anti-malware يعمل Scan تلقائي لما الـ Media يتوصل".
- ⚠ المحاضر قال إن الـ Full scan بيتعمل "كل يوم" في مثال، ومفيش رقم ثابت في المعيار.

### معناه بالظبط
- ✅ **5.3.1**: "The anti-malware solution(s) is kept current via automatic updates."
- ✅ **5.3.2**: "The anti-malware solution(s): performs periodic scans and active or real-time scans."
- ✅ **5.3.3**: "For removable electronic media, the anti-malware solution(s) performs automatic scans when the media is inserted, connected, or logically mounted."
- **Automatic update**: التحديث بيتعمل لوحده من غير تدخل.
- **TRA (Targeted Risk Analysis)**: تحليل مخاطر بيتوثق فيه قرارات زي الفترة بين كل Scan. ✅ ده المرونة اللي المعيار بيسمحلها (Customized approach).

---

## 5.6 — Active و الـ Disable (التعطيل من اليوزر)

### المحاضر قال
- الـ Anti-malware **ممنوع يتعطل** من اليوزر العادي. اليوزر مش بيقدر يقفل الـ Service بتاعه.
- المحاضر قال: "لو محتاج يتعطل (مثلاً لتركيب برنامج)، لازم Admin يعمله، وبتوثيق، ولفترة محدودة".
- المحاضر قال: "الـ Admin اللي بيعطل الـ Anti-virus لازم يكون عنده Approval، ويتسجل في الـ Log".
- المحاضر قال: "المسؤول عن الـ Anti-malware هو الـ IT Security، والمسؤول عن الجهاز نفسه هو صاحب الجهاز (الـ System owner)".

### معناه بالظبط
- ✅ **5.3.3**: الـ Anti-malware لازم يكون **Active** (شغال) ومش ممكن المستخدم يعطله.
- **Privilege**: صلاحية. الـ User العادي مش بيملك صلاحية التعطيل.
- **RACI** (⚠ مش جزء من التسجيل بالاسم): الـ Responsible والـ Accountable، والمحاضر ربط الـ Requirement 5 بـ Requirement 3 و12.

---

## 5.7 — Audit Logs للـ Anti-malware (5.3.4 و10.5.1)  [من Req5End_AuditLogs_SIEM]

### المحاضر قال
- الـ **Logs** بتاعة الـ Anti-malware لازم تتسجل وتتحفظ.
- المحاضر قال: "الـ Logs بتتبعت لـ **SIEM** (السيم)، والـ SIEM بيعمل **Correlation** (ربط الأحداث ببعض) و**Alerting** (تنبيه)".
- المحاضر قال: "فريق **SOC** (مركز العمليات الأمنية) بيتابع الـ Logs 24/7".
- المحاضر قال: "الـ Automated log review بيعمل Alert لو فيه حاجة غير طبيعية".
- المحاضر قال: "لو حد عمل Stop للـ Anti-virus، ده لازم يتبلغ عنه".

### معناه بالظبط
- ✅ **5.3.4**: "Audit logs for the anti-malware solution(s) are enabled and retained in accordance with Requirement 10.5.1."
- ✅ **10.5.1**: الـ Logs بتتحفظ **12 شهر**، منهم **3 شهور** متاحة فوراً.
- **SIEM (Security Information and Event Management)**: نظام بيجمع الـ Logs من كل الأجهزة ويحللها.
- **Correlation**: ربط حدثين أو أكتر ببعض عشان يطلعوا معنى (مثلاً: فشل تسجيل دخول + تعطيل Anti-virus = هجوم محتمل).
- **SOC (Security Operations Center)**: فريق بيراقب الأمن على مدار الساعة.

---

## 5.8 — Anti-phishing (5.4.1)  [من Req5End_AuditLogs_SIEM]

### المحاضر قال
- الـ **Phishing** = رسالة مزيفة (إيميل أو رسالة أو لينك) بتخدع الموظف عشان يدي بياناته أو يفتح ملف فيه فيروس.
- المحاضر ذكر إن حملات Phishing كتير بتيجي على **LinkedIn** وإيميلات، وشكلها بيبان حقيقي.
- المحاضر قال: "لازم يكون فيه **Mechanism** (آلية) للكشف والحماية من الـ Phishing (زي Email filtering و Phishing detection)".
- المحاضر قال: "الـ Phishing مش بيتعالج بالـ Anti-malware بس، لازم كمان تدريب للموظفين".

### معناه بالظبط
- ✅ **5.4.1**: "Processes and automated mechanisms are in place to detect and protect personnel against phishing attacks."
- **Phishing**: هجوم هندسة اجتماعية (Social engineering) بيستخدم رسالة مزيفة.
- **Email filtering**: فلتر على الإيميل بيكشف الروابط والملفات الخبيثة.
- ✅ ده مرتبط بـ 12.6.3 (تدريب التوعية الأمنية).

---

## 5.9 — Behavior Analysis (تحليل السلوك)  [من Req4End_Req5Start]

### المحاضر قال
- الـ Anti-malware الحديث بيعمل **Behavior analysis** (تحليل السلوك): لو موظف بيفتح اللابتوب كل يوم الساعة 9، ولو فتحه فجأة الساعة 5 الفجر، ده **Anomaly** (شيء غير طبيعي) والـ Anti-malware بيبلغ عنه.
- المحاضر قال: "التحليل السلوكي بيكشف الـ Malware الجديد اللي مالوش Signature".

### معناه بالظبط
- **Behavior analysis / Heuristic**: كشف الخطر بالسلوك مش بالتوقيع.
- **Anomaly detection**: اكتشاف السلوك الغريب.

---

## 5.10 — Zero-day و الـ Vendor (من Req5_ZeroDay)

### المحاضر قال
- **Zero-day**: ثغرة جديدة لسه ما اتعرفتش، والمهاجم بيستغلها قبل ما الـ Vendor يعمل Patch.
- المحاضر قال: "الـ Vendors الكبار (زي Kaspersky و Symantec) بيتعاونوا مع بعض ويتبادلوا المعلومات، والـ Signature بيتحدث فوراً".
- المحاضر قال: "الـ Zero-day مش بيتكشف غير لو حد ضرب الـ Malware على جهاز معين الأول". ⚠ ده تفسير المحاضر، والـ Anti-malware بيكشف الـ Zero-day بالـ Heuristic أو Behavior.
- المحاضر قال: "الـ Incident response لازم يكون موجود عشان لو حصل Zero-day".

### معناه بالظبط
- ✅ ده مرتبط بـ 6.3.3 (Patch الـ Critical خلال شهر) و12.10 (Incident response).
- **Incident response**: خطة الرد على الحوادث.

---

## 5.11 — Scan و الـ TRA و الـ Evidence (تفاصيل من Req5_ZeroDay)

### المحاضر قال
- **Full scan vs Incremental scan**: الـ Full scan بيفحص كل حاجة (بيطول). الـ Incremental بيفحص التغييرات بس.
- المحاضر شرح الـ **TRA للـ Anti-malware**: بيتحدد فيه: تكرار الـ Scan، ونوعه، والـ Systems اللي Not at risk. ولازم يتراجع كل سنة.
- المحاضر قال: "الـ TRA لازم يتوثق (Documented) ويتراجع (Reviewed) كل سنة".
- المحاضر قال: "لو الـ System اتغير من Not at risk لـ At risk، لازم يتعمله Anti-malware".

### معناه بالظبط
- **Full scan**: فحص شامل.
- **Incremental scan**: فحص للتغييرات.
- ⚠ المحاضر ربط الـ TRA بـ "كل سنة"؛ المعيار بيقول إن الـ TRA لازم يتراجع كل 12 شهر (12.3.1).

---

## 5.12 — ملخص الـ Requirement 5 (المراجعة)

| الموضوع | المطلوب | المعيار (✅) |
|---|---|---|
| Policy | مكتوبة ومحدثة | 5.1.1 |
| Anti-malware على كل الـ Components | إلا اللي Not at risk موثّق | 5.2.1 |
| Not at risk Evaluation | دوري وموثق | 5.2.3 |
| Detect و Remove/Block | لكل أنواع الـ Malware المعروفة | 5.2.2 |
| Automatic updates | يوميًا | 5.3.1 |
| Periodic + real-time scans | حسب الـ TRA | 5.3.2 |
| Removable media scan | تلقائي عند التوصيل | 5.3.3 |
| Audit logs | بتتسجل وبتتحفظ 12 شهر | 5.3.4 / 10.5.1 |
| Anti-phishing | Mechanism + تدريب | 5.4.1 |
| Anti-malware شغال | المستخدم ما يقدرش يعطله | 5.3.3 |

---

> **الخطوة الجاية:** Requirement 6 (التطوير الآمن، Patching، Change Management، والـ WAF).
