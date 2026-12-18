# تفريغ الصور: سبورات وشرايح (الدفعة الجديدة، 12 صورة)

ملاحظة: التفريغ ده من الصور نفسها. الكلام المكتوب بخط اليد ممكن يكون فيه غلط، والعلامة ⚠ معناها كلمة مش واضحة.

## 1 و2: سبورة Settlement & Reconciliation (زاويتين)
- Switch → Settlement & Reconciliation ← CMS ← Core banking.
- من الـ Settlement & Reconciliation: Payment GW، و MC، و EBC، و VISA.
- على اليمين قائمة: 1 Issuance، 2 Delivery، 3 Activation & set PIN، 4 Authorization (Card present / Card not present)، 5 Settlement & Reconciliation، 6 Fraud، 7 Chargeback / claim، 8 Call centre.

## 3 و4: سبورة تشغيل البنك (زاويتين)
- Pre-personalization → HSM. Personalization → HSM.
- MIS، Switch: HSM، Visa Base / Edit package / VCR، VIP، Mastercard File Express / MIP، Meza portal.
- Fraud.
- ATM → Aptra، Vision، Exchange، Solidgro. ⚠ (كلمات مش واضحة)
- POS → Tr1 S. ⚠ Vignamics / Symantec EBR (مكتوبة بخط أزرق)
- Settlement / Reconciliation.
- IVR → Agent، Call manager.
- Online / Mobile.
- IPN.
- ACH، Collection.

## 5: سبورة (جزئية)
- القائمة اليمين: 9 Channels: IPN، Online / Mobile.

## 6: شريحة Delta Gate Bank (ecosystem)
- البنك في النص. حواليه: Cards، Transfers، Card switch، Ledger interface، Payment hub، Core ledger.
- برا: External card processor، External payment network، Telecom carrier.
- تحت: Identity، Network، Skilled operations staff.
- الدوائر: Customer services، Bank systems، Shared support، External suppliers، Bank boundary، Shared concentration points.
- الروابط: depends on (سهم أسود)، supports (سهم أزرق متقطع).
- الأشكال في الـ legend: roster for staff، service test for systems، agreement for suppliers، joint exercise for suppliers.

## 7: شريحة Apple Pay مقابل Google Pay (Security)
- Apple Pay: 1 Card info → 3 Store to chip (Device Account Number DAN) → 4 DAN للـ E-commerce server → 5 DAN للبنك. وفي 2 بيتبعت الـ credit card info للبنك.
- Google Pay: 1 Card info → 2 Store info to Google server → 3 Payment token للموبايل → 4 Payment token للـ E-commerce server → 5 Payment token لـ Google server → 6 Card info للبنك.
- الفكرة: Apple بتخزن الـ DAN في الـ chip، و Google بتخزن الـ card info في سيرفرها وبتبعت token للتاجر.

## 8: شريحة (fictional) Escalation and activation swimlane
- Lanes: Monitoring and service desk، Duty incident manager، Crisis leader، Technology and business recovery teams.
- الخطوات: 1 Notify (detect service loss, records time and scope)، Assess impact against approved activation criteria. 2A Criteria met → Incident handling with reassessment. 2B Criteria not met. Crisis leader: 3 Declares continuity activation, records priorities and decision → Schedules reviewed status updates. 3 Authorize approved recovery → Technology teams validate dependencies and execute approved plans. 4 Report constraints back.
- Legend: Handoff، Approval gate، Evidence records.

## 9: شريحة (fictional) Communication flow during a crisis
- Crisis coordinator في النص: Maintains single fact base، Maintains decision log.
- Technology lead و Business operations lead بيبعتوا verified status، وبيرجعوا acknowledgments و new impact reports.
- Unverified reports (held for checking، not published as facts) بتتراجع للتحقق.
- Compliance: advise on applicability and notices.
- Communications: fact base، decision log، context، review. بتوزع على Staff، Customers، Regulators (where applicable)، Partners، publish through approved channels.
- Evidence publication log و Approval reference: records.

## 10: شريحة (filled in) ATM PIN flow with trust boundaries
- ATM PIN-entry device (secure device boundary) → Encrypted PIN block + transaction reference → Bank ATM switch (acquiring administration) → Acquiring HSM (secure cryptographic boundary) → Translated encrypted PIN block → Network processor (payment-network responsibility boundary) → Issuer switch → Issuer HSM.
- Verification result بيرجع من Issuer HSM للـ Issuer switch.
- الخط السفلي: Status only بين الـ device والـ switch وبين المكونات.
- Legend: Evidence device inventory، Approved flow and zone mapping، Sanitized audit events، Responsibility agreement.

## 11: سبورة (نفس الفكرة الكاملة)
- Pre-personalization → HSM، Personalization، CMS، Switch، Fraud، ATM، POS، Settlement / Reconciliation، IVR، Online / Mobile، IPN، ACH، Collection (نفس بند 3).
- قائمة اليمين من 1 لـ 8 (نفس بند 1) وبند 9 Channels: IPN، Online / Mobile.

## 12: سبورة Systems controls map
- الأنظمة: Windows، Linux، Unix (AIX، HP-UX، Solaris)، AS400، HP-NonStop، z/OS.
- قواعد البيانات: Oracle، SQL Server، PostgreSQL، MongoDB، MySQL، DB2 (⚠ بعض الكلمات مش واضحة).
- عمود تاني: AD، DHCP، DNS، IAM، PAM، NTP، Monitoring، Backup، AV/EDR، Patch، VA، SEIM، FIM، Firewall/Network، WAF، IPS/IDS، MFA.
- الدوائر: Out، Non-CDE، CDE.
- قائمة الضوابط (من اليمين): 1 Identification، 2 Auth، 3 Authorization، 4 Patches، 5 Hardening (مع NTP و sample?)، 6 Audit (enabled/disabled)، 7 Audit policy، 8 SIEM.

## ملاحظة عن الترتيب
- الصور مش مرقمة من الفون بالترتيب اللي بعته، فالأرقام هنا حسب الترتيب اللي اتعرضوا بيه في الرسالة.
- الشرايح (6 و7 و8 و9 و10) بتتكلم عن الـ ecosystem والـ crisis والـ tokenization والـ PIN flow، وده بيترابط مع PCI DSS و PIN و BCM.
