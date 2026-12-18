# R11 — Requirement 11: اختبار أمان الشبكات والـ Systems بشكل دوري

> ⚠ = محتاج تأكيد. ✅ = النص متراجع في PCI DSS v4.0.1.

## 11.2 — الـ Wireless (Scan وInventory)  [PCI_Recording_WirelessInventory_InternalScans_RiskRanking_Remediation_Certification]
- ✅ **11.2.1**: لازم يتعمل تست لوجود Access Points (Wi-Fi) كل فترة، وكل الـ APs (مصرح بيها وغير مصرح بيها) لازم تتكشف وتتحدد.
- ✅ **11.2.2**: لازم يكون فيه **Inventory** للـ Authorized Wireless Access Points، مع Business Justification، وتتسجل فيه الـ Locations.
- المحاضر شرح الـ Inventory بمثال: AP في الـ Data Center لأسباب تشغيلية، و AP في دور معين لأن فريق معين بيتصل عليه، وده لازم يتبرر بالـ Business Justification.
- الـ Wireless مرتبط بالـ Segmentation (من Requirement 1.3.3): أي Wireless ممكن يوصل للـ CDE لازم يعدي على Firewall.

## 11.3 — Internal Vulnerability Scan (IVS)
- ✅ **11.3.1**: الـ Internal Scans لازم تتعمل **كل 3 شهور على الأقل** (يعني 4 مرات في السنة / Quarterly).
- ✅ الـ High-risk و Critical لازم يتحلوا، وبعدين لازم **Rescan** يتعمل يتأكد إنهم اتحلوا.
- **Ranking**: الـ Vulnerabilities بتتصنف بـ **CVSS** + **موقع الـ Asset** (Position)، مش بس CVSS لوحده. الـ Ranking ده بيتحدد في Requirement 6.3.1 (زي ما المحاضر قال).
- المحاضر قال: الـ Report ممكن يفضل فيه Low و Medium، بس **مش لازم يبقى فيه High أو Critical** بعد الـ Remediation.
- **Rescan**: لازم يتعمل لحد ما ميبقاش فيه High أو Critical. لو الكوارتر الأول طلع 500 High و100 Critical، لازم يتحلوا ويتعمل لهم Rescan، ولو الكوارتر التاني طلع High/Critical تاني يتحلوا تاني.
- **Patch Released Today**: لو صدر Patch النهارده، الـ Scan اللي اتعمل امبارح ممكن يبقى ماعادش دقيق. فالـ Vulnerability Database لازم يتحدث باستمرار (Automated update) عشان الـ Scan يطلع Results حديثة.
- **Patch Management للـ Scanner نفسه**: الـ Scanner (الأداة) لازم هي كمان تتحدث (Patch) بشكل دوري، ودي جزء من الـ Process.

### Targeted Risk Analysis للـ Medium/Low (المحاضر قال)
- الـ Low و Medium مش لازم يتحلوا فورا، بس لازم يبقى ليهم **Target Time Frame** (3 شهور، 6 شهور، أو سنة) حسب الـ Exposure.
- السبب: الـ Exposure بتاعهم مش عالي، فالـ Risk على الـ CDE أقل.
- ⚠ الـ Timeframes دي حددها المحاضر، وده Customized Approach محتاج Targeted Risk Analysis مكتوبة.

### Qualification للـ Scanner / الشخص اللي بيعمل الـ Scan
- ✅ الـ Scan لازم يتعمل بواسطة **Qualified Personnel** (أشخاص مؤهلين).
- المحاضر قال: الشخص لازم يكون عنده Certification/خبرة في الـ Vulnerability Testing، ومش ممكن يكون مسؤول عن الـ Network ويعمل الـ Scan بنفسه لو ده بيأثر على الـ Independence.
- ✅ لازم يكون فيه **Organizational Independence**: الـ Tester مش لازم يكون بيرفع Report لنفس الشخص اللي بيعمل الـ Scan، عشان النتيجة ما تتغيرش.

### Evidence (للـ Assessor / QSA)
- المحاضر شرح تقسيم الـ Evidence:
  - **لو انت جديد (First Time Certification)**: الـ Evidence بيتاخد مرة واحدة من آخر Quarter بس.
  - **في الـ Renewal**: بيتاخد Evidence لكل الـ Quarters (4 مرات في السنة للـ Quarterly).
  - **Requirements اللي بتتعمل مرتين في السنة**: بياخد مرة من آخر Period.
- الـ Evidence بيتاخد من آخر ربع سنة (Last Quarter) للـ Requirements الـ Quarterly.
- ⚠ القاعدة دي بتختلف بين الـ Assessor والـ Entity، ومحتاجة تتأكد من الـ ROC Reporting Instructions.

## 11.4 — Penetration Testing (من تسجيلات الـ Segmentation والـ Scope)
- ✅ **11.4.5 (Segmentation)**: لو Segmentation بيفصل الـ CDE، لازم يتعمل **Penetration Test** على الـ Segmentation Controls:
  - كل **12 شهر** وبعد أي تغيير في الـ Segmentation.
  - يغطي كل الـ Segmentation Controls المستخدمة.
  - حسب الـ Methodology المحددة للـ Entity.
  - يثبت إن الـ Controls شغالة وفعالة، وإنها بتفصل الـ CDE عن كل الـ Out-of-Scope.
- المحاضر قال: **Segmentation Report مش Mandatory**، ده Policy مش Requirement (ده كلام المحاضر، ومحتاج تأكيد بالـ ROC Template).
- المحاضر قال كمان: الـ Penetration Test بيتعمل **مرة كل سنة** للـ Internal والـ External، وده Frequency بتاع 11.4.2 و11.4.3 ⚠ (لازم نتأكد).
- **Port Scan Timeout**: مش دليل قاطع إن الـ Segmentation شغال، لازم يتتأكد مع فريق الشبكة. ومن الممكن الـ Team يعمل Shutdown للـ Port مؤقتا عشان يثبت النتيجة.
- **Sampling للـ Segments** (المحاضر قال: 10 → 5، 20 → 4 أو 5): ⚠ الرقم ده ماتأكدش من المعيار.

## 11.4 (Activities) — الأنشطة الـ 7 اللي المحاضر ذكرها
1. Wireless Scan
2. Internal Network Pentest
3. External Network Pentest
4. Internal Vulnerability Scan
5. External Vulnerability Scan
6. Segmentation Pentest
7. Application Pentest
- المحاضر قال: الأنشطة دي لازم تتعمل بـ Methodology مكتوب، وفيها Policy للـ Vulnerability Management.
- ⚠ التكرار (Frequency) لكل نشاط محتاج تأكيد من Requirement 11 بالتفصيل.

## 11.4 + Compensating Control للـ Vulnerability اللي مالهاش Remediation
- لو عندك جهاز End-of-Life ومش متاح له Patch:
  - لازم **Compensating Control**: Restrict Access، Limit Path (قلل مسار الوصول).
  - **Targeted Risk Analysis** للجهاز ده.
  - **Risk Acceptance Memo** موقّع من الإدارة (Minutes of Meeting للـ Board).
- ⚠ المحاضر قال إن الـ Risk Analysis لازم يعملها QSA/Consultant. ده محتاج تأكيد: المعيار بيقول إن الـ Entity هي اللي بتقرر وتوافق، مش QSA بالضرورة.

## الخلاصة (مراجعة سريعة)
- 11.2 Wireless scan + Inventory.
- 11.3 Internal scan كل ربع سنة + Rescan لحد ما يخلص High/Critical + Qualified & Independent.
- 11.4 Pentests + Segmentation Pentest كل سنة وبعد أي تغيير.
- أي Medium/Low ليه Target Time Frame مكتوب في Risk Analysis.

## 11.5 — Authenticated vs Unauthenticated Scans  [PCI_Recording_Authenticated_vs_Unauthenticated_Scans_Pentest_ASV_Invalid_Scan]
- المحاضر شرح:
  - **Unauthenticated (Non-credentialed) Scan**: الـ Scanner بيفحص من بره بدون يوزر وباسورد. بيطلع فايندنجز أقل (مثال: 500–700).
  - **Authenticated (Credentialed) Scan**: الـ Scanner بيدخل بيوزر وباسورد على السيستم، فبيشوف الـ Packages والـ Patches والـ Configurations، وبيطلع فايندنجز أكتر (مثال: 80,000 فايندنج ⚠ رقم المحاضر).
  - المحاضر قال: الـ Authenticated أدق وأشمل، والـ Unauthenticated بيقيس الـ Exposure من بره.
- ✅ الـ **Internal Vulnerability Scan** لازم يتعمل **Authenticated** (ده مش شرط في المعيار 11.3.1.x بس المحاضر قال إنه الأفضل والـ Assessor بيتوقعه).
- ✅ الـ **External ASV Scan** بيتعمل **Unauthenticated** (المحاضر قال).
- **الفرق بين الـ Scans والـ Pentest**:
  - Vulnerability Scan: أداة (Tool) بتشتغل تلقائياً وبتطلع قايمة فايندنجز. مش بتستغل الـ Vulnerability.
  - Penetration Test: إنسان (Human Element) بيستغل الـ Vulnerability ويثبت إنها بتأثر.
- ✅ **Internal / External Pentest**: الـ Pentester بيبعت Requests ويتابع الـ Response، وبيحدد الـ Severity بنفسه (Subjective).
- المحاضر قال: الـ Pentest **لازم يكون Clean** (مفيش أي Finding)؛ ⚠ ده مش شرط في المعيار؛ المعيار بيطلب إن الـ Findings تتحل وتتعمل لها Retest.
- ✅ **Exploit**: الـ Pentest ممكن يعمل Exploit؛ ولو حصل Crash للسيستم يتوثق. المحاضر قال: "لو وقعت السيستم كله، ده مش مقبول في الـ Production".
- ✅ **Invalid Scan** (المحاضر شرح): لو الـ Scan اتعمل على Public IP بتاع الـ Entity وفيه فايندنجز، والـ Scan نفسه اتعمل من الداخل بـ Credentials، الـ ASV بيعتبره **Invalid** لأن الـ External Scan لازم يكون من الخارج.
- ✅ **Concurrent Session** (من المحاضر): لو الـ Scanner عمل 2 Sessions بنفس الـ User في نفس الوقت، ده بيتسجل كـ Finding.

## 11.6 — Vulnerability Management Lifecycle (المحاضر قال)
1. **Identify**: الـ Scan يطلع الـ Vulnerabilities.
2. **Rank**: بـ CVSS + Asset Position (مش CVSS وحده).
3. **Remediate**: High/Critical لازم تتحل خلال الكوارتر؛ Medium/Low بـ Target Time Frame.
4. **Retest / Rescan**: للتأكد إنها اتحلت.
5. **Report**: Evidence للـ Assessor.
- المحاضر قال: **Target Risk Analysis** لأي Vulnerability مش هتتحل في الـ Timeframe.
- المحاضر قال: الـ Vulnerability Database لازم يتحدث يومياً (Automated update) عشان الـ Scan يكون دقيق.

## 11.7 — ASV (Approved Scanning Vendor) و External Scan
- ✅ **11.3.2**: الـ External ASV Scan بيتعمل **كل ربع سنة** (Quarterly) بواسطة ASV معتمد من PCI SSC.
- ✅ الـ ASV بيعمل Scan، ولو فيه Failing Findings (CVSS ≥ 4.0 ⚠ حسب المعيار الحالي) لازم تتحل وتتعمل Rescan.
- المحاضر قال: الـ ASV Report لازم يتقدم للـ Assessor كـ Evidence.
- ⚠ المحاضر قال إن الـ **Invalid Scan** ممكن يتعمل فيه Re-run.

## 11.8 — Penetration Test Frequency و Service Provider  [PCI_Recording_Pentest_Methodology_ServiceProvider_Frequency_ChangeDetection_Tamper]
- ✅ **11.4.2 / 11.4.3**: الـ **Internal** و**External Penetration Test** بيتعمل **مرة كل سنة** على الأقل، وبعد أي Significant Change.
- ✅ **Service Provider** (المحاضر قال): الـ Pentest بيتعمل **مرتين كل سنة** (كل 6 شهور) — ده متفق مع الـ Additional requirement للـ SP (⚠ محتاج تأكيد الرقم).
- المحاضر ذكر مثال: شركة موبايل ماني (Mobile Money) بتطبع وتكرر كروت → تعتبر **Service Provider** → Pentest مرتين في السنة.
- ✅ **Pentest Methodology**: لازم يكون موثق، ويتذكر في الـ Report (internal و external).
- ✅ **Segmentation Test**: لو الـ Entity بتعمل Segmentation، الـ Pentest بيتعمل على الـ Segmentation Controls كل سنة وبعد التغيير (11.4.5). ولو Service Provider: كل 6 شهور (11.4.6).
- المحاضر قال: الـ **Pentest** ممكن يتعمل من **Internal Team** أو **External Vendor**، وكله مقبول لو مؤهل. الاستثناء الوحيد: **External ASV Scan لازم يكون من ASV معتمد**.
- ✅ **Non-exploited Vulnerabilities**: الـ Vulnerability اللي متعملهاش Exploit ممكن تبقى Information فقط (زي ما المحاضر قال)، لكن لازم تتحل حسب الـ Risk.
- ✅ **Pentest بيتعمل على الـ Internal IP** (من جوه الشبكة) وعلى الـ External IP (من بره).
- المحاضر شرح: البنك الصغير ممكن يكون عنده 2–8 Public IPs بس، مش 50–60.

## 11.9 — Change Detection و Tamper Detection (11.5.2 و 11.6.1)  [نفس التسجيل]
- ✅ **11.5.1**: الـ **Intrusion Detection / Prevention (IDS/IPS)** لازم يبقى شغال على كل الـ Perimeter و على الـ CDE.
- ✅ **11.5.2 (Change Detection)**: لازم يكون فيه **Change-detection Mechanism** (زي FIM) على الـ Critical Files، وبيتعمل له **Comparison مرة في الأسبوع على الأقل** (Weekly).
  - المحاضر قال: الـ Critical File Comparison بيتعمل بين الـ Current Copy وبين الـ Baseline/Backup عشان يتأكد إنهم متطابقين.
  - بيتبلغ عن: Unauthorized modification، Change، Addition، Deletion.
- ✅ **11.6.1 (Tamper Detection)**: على الـ Payment Pages لازم يكون فيه **Tamper Detection** يبلغ الموظفين عن أي تعديل غير مصرح في الـ HTTP Headers أو الـ Script Content (Security-impacting).
  - المحاضر قال: ده متعلق بالـ Script Integrity (6.4.3).
- ✅ **Alert Triggers**: أي تغيير في الـ Critical Files أو الـ Payment Page = **Alert** فوري.
- ✅ **Change Detection** متعلق بالـ Requirement 11.5.2 (وده اللي المحاضر قال إنه "زي الفايل انتجريتي مونيتورنج").
