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
