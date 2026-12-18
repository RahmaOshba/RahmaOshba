# R10 — Requirement 10: تسجيل ومراقبة كل الوصول (Logging & Monitoring)

> ⚠ = محتاج تأكيد أو التفريغ فيه غلط محتمل. ✅ = متراجع في PCI DSS v4.0.1 (10.2.1 Audit logs enabled، 10.2.1.x الأحداث، 10.4.1 Log review، 10.5.1 Retention 12 شهر، 10.6.1 NTP، 10.7.2 Control failures).
> المصادر: AuditLogs_Enabled_Events_NetworkTraffic ✅ (جزء)، NTP_Designated_Servers_TimeProtection_ControlFailures ✅ (جزء)، Authentication_Audit_Services_Assessment_Checklist ✅ (جزء). لسه: AuditLog_Details_Protection_IntegrityMonitoring_DailyReview، Requirements_5_to_12_Overview_Log_Review_Shifts_Scans_Background_Checks، Logs_NoCredentials_8.6.3_TRA_Passwords.

## 10.1 — Audit Logs مفعّلة (10.2.1)
- ✅ **10.2.1**: الـ Audit Logs لازم تكون **Enabled & Active** على كل System Components و Cardholder Data.
  - المحاضر وضح: لو السيستم ما اتعملش له Audit enable، ما فيش حاجة هتتسجل حتى لو متكامل مع SIEM.
- المحاضر فرّق بين:
  - **Network Traffic Logs** (زي الـ Packet capture) — ⚠ المحاضر قال إن ده **مش** Audit Log؛ ده Monitoring/Forensics.
  - **Security Event Logs** (زي "Login failed" أو "User added") — ده الـ Audit Log الحقيقي.
- المحاضر شرح مثال: عصام دخل من جهازه على الـ Firewall وكتب Username و Password غلط؛ الـ Firewall بيكتب Event `Insufficient login credentials` → الـ Log → Parsing → Event → SIEM.

## 10.2 — الأحداث اللي لازم تتسجل (10.2.1.x)
المحاضر ذكر إن فيه **7 أحداث** لازم تتسجل (وفي الـ PDF تفاصيلها في 10.2.1.1 إلى 10.2.1.7):
1. **كل Access للـ Cardholder Data** (من أي Individual user).
2. **كل Action بيعمله أي حد عنده Administrative Access** (كل الـ Admin actions).
3. **Access لـ Audit Logs** نفسها.
4. **Invalid Logical Access Attempts** (محاولات دخول فاشلة).
5. **كل تغيير في الـ Identification/Authentication Credentials** (زي إنشاء/حذف اليوزر، تغيير الباسورد، ترقية الصلاحية).
6. **Initialization / Start / Stop / Pause للـ Audit Logs**.
7. **Creation & Deletion للـ System-level Objects** (زي ملفات أو جداول النظام).

- المحاضر قال: "الـ Requirement ده ممكن يتكرر 3 مرات في الـ PDF — مرة للـ User، ومرة للـ Admin، ومرة للـ Interactive Login". ✅ ده متفق مع 10.2.1.x.
- المحاضر قال إن الـ Audit Log لازم يسجل: **User ID، Event Type، Date & Time، Success/Failure، Origin (IP)، Affected Resource**.

## 10.3 — حماية الـ Audit Logs (10.3.x)  [جزء من AuditLog_Details — لسه]
- ✅ الـ Logs لازم تتحمي من التعديل أو الحذف (Integrity).
- ✅ الـ Logs لازم تتخزن في مكان منفصل (Centralized، زي SIEM).
- ✅ **Retention 12 شهر** (10.5.1)، منهم **3 شهور** متاحة فوراً للـ Review (⚠ المحاضر قال كده).

## 10.4 — Log Review (10.4.1 و10.4.1.1)
- ✅ **10.4.1**: الـ Logs لازم تتراجع **يومياً** (Daily Review) — المحاضر قال: "فريق SOC بيتابع 24/7 والـ Automated Log Review بيبعت Alert".
- ✅ **10.4.1.1**: الـ Automated Review tools مسموح بيها، بس لازم تتراجع الـ Alerts.
- المحاضر قال: الـ **Shifts** (الورديات) بتكون موزعة بحيث الـ SOC يغطي 24/7.

## 10.5 — الوقت (NTP) (10.6.x)  [من NTP_Designated_Servers]
- ✅ **10.6.1**: كل الـ System Clocks لازم تتزامن باستخدام **NTP** (Network Time Protocol).
- ✅ **10.6.2**: لازم يكون فيه **Designated Time Server** (سيرفر مركزي موثوق) — مش Single Point of Failure:
  - لازم يكون فيه **أكتر من واحد** (Primary + Secondary / Pair) عشان لو واحد وقع يشتغل التاني.
- ✅ **10.6.2**: الـ Central Time Server بياخد الوقت من **مصدر خارجي معتمد** (زي NIST أو Time Server معتمد) — الوقت بيكون بـ **UTC**.
- ✅ **10.6.3**: الـ Time Settings محمية — **اليوزر العادي ممنوع يغير الوقت أو التاريخ**؛ لو فيه تغيير لازم يكون عن طريق Admin وبتوثيق.
  - المحاضر مثال: اليوزر مش ممكن يعمل Change Date/Time على اللابتوب بتاعه.
- المحاضر قال: الـ Time Zone ممكن يختلف (زي مصر UTC+2) بس الـ Logs بتتخزن بـ UTC عشان تبقى موحدة.

## 10.7 — Failure of Critical Security Controls (10.7.x)  [من NTP_ControlFailures]
- ✅ **10.7.1 / 10.7.2**: أي فشل في الـ Critical Security Control System لازم يتعمله **Detection، Alerting، وRemediation** بسرعة.
- الـ Critical Security Control Systems (المحاضر ذكرهم):
  - Firewalls، Routers، Switches.
  - IDS/IPS (Intrusion Detection/Prevention).
  - Anti-malware.
  - Physical access control (CCTV، Access cards).
  - Logical access control (MFA، Passwords، PAM، SSO).
  - Segmentation controls.
  - Audit Log systems.
- ✅ لازم يكون فيه **Incident Response Ticket** لكل فشل، يتسجل فيه:
  - Date & Time للفشل.
  - الـ Duration (مدة الفشل).
  - الـ Root cause.
  - الـ Restoration (إزاي اتصلح).
  - الـ Impact (ايه اللي اتأثر).
  - الـ Type (Malware، DoS، Unauthorized access...).
  - الـ Actions اللي اتعملت.
- المحاضر قال: لازم يكون فيه **Playbook** (دليل) "لو حصل كذا، أعمل كذا".
- المحاضر قال: "Additional requirement for service providers only" في 10.7.x بعض النقط: ⚠ (الجزء ده الـ SP بيزود عليه Log review وSecurity testing tools زي Nessus).

## 10.8 — Audit Log Review Tools (من Authentication_Audit_Checklist)
- المحاضر شرح **Auditor Checklist** للـ Windows:
  - **Audit Policy** (على Windows): `auditpol /get /category:*` ⚠ (ده اسم الأمر الحقيقي؛ المحاضر ذكر MMC/gpedit).
  - الـ Audit Policy لازم تكون **Enabled** لـ: Logon، Account Management، Policy Change، Privilege Use.
  - **Security Log** (Event Viewer) — الأحداث 4624 (Successful logon)، 4625 (Failed logon)، 4720 (User created)، 4726 (User deleted)، 4723/4724 (Password change) ⚠ (أرقام من معرفة عامة، مش من التفريغ).
- المحاضر قال: **Windows Password Policy**: Minimum length، Complexity، History، Lockout، Expiry — بتتشاف من `gpedit.msc` أو `secpol.msc`.
- المحاضر قال: الـ Linux: `/etc/login.defs` (Password Aging)، `/etc/security/pwquality.conf` (Complexity)، `/etc/security/faillock.conf` (Lockout)، و`/var/log/auth.log` أو `/var/log/secure` (Logs).
- المحاضر قال: **Oracle**: `DBA_PROFILES` و`DBA_AUDIT_TRAIL` ⚠ (من التفريغ: "يوزر بروفايل").

## 10.9 — الـ Auditor Procedures (من التسجيلات)
- ✅ الـ Auditor بيعمل:
  1. **Interview** للـ Admin.
  2. **Observe** الـ Configuration على الـ System (Screenshot أو Output).
  3. **Sample** — مش كل الـ Systems؛ بياخد Sample حسب الـ Risk.
- ✅ **Test Event**: المحاضر قال: "عشان تختبر الـ Log، اعمل ملف اسمه `PCI_test` وامسحه، وشوف الـ SIEM بيسجل الـ Create والـ Delete مع الـ User والوقت والـ IP".

## 10.10 — الـ Logging مع SIEM (Integration)
- ✅ كل الـ Logs لازم تتجمع في SIEM مركزي.
- ✅ الـ SIEM بيعمل **Correlation** (ربط الأحداث) وبيبعت **Alerts**.
- المحاضر قال: "الـ SOC بيتابع الـ Alerts 24/7".

## 10.11 — ملخص سريع
1. Audit Logs enabled على كل Systems + Card Data.
2. 7 أنواع أحداث لازم تتسجل (وأي Admin action).
3. Logs محمية، محفوظة 12 شهر (3 شهور متاحة فوراً).
4. Log Review يومي (SOC 24/7 + Automated).
5. NTP مركزي بـ Pair، UTC، ومحمي من تغيير المستخدمين.
6. فشل Critical Controls: Detect → Alert → Respond → Document.

## 10.12 — حماية الـ Audit Logs (10.3.x)  [PCI_Recording_AuditLog_Details_Protection_IntegrityMonitoring_DailyReview]
- ✅ **10.2.2**: كل Audit Log Entry لازم يتسجل فيه على الأقل: **User Identification، Type of Event، Date & Time، Success/Failure Indication، Origin of Event، Identity or name of affected data/system/resource**.
- المحاضر شرح: الـ Logs فيها **Event Type**: Create / Delete / Logon / Logout / Access؛ و**Outcome**: Success / Failure.
- ✅ **10.3.1**: الـ Audit Logs لازم تتحمي من **أي Modification أو Deletion** من الأفراد (Individuals).
  - المحاضر قال: لو حد غيّر الـ Log بعد ما اتكتب، الـ Integrity بتاعها بتتضيع، ومينفعش نثق فيها.
  - ✅ الـ Logs تتحفظ في **Central Log Server** أو **Secure Internal Log File** (مش على الجهاز نفسه).
- ✅ **10.3.2 / 10.3.3**: الـ Logs لازم تتعمل لها **Backup** بسرعة لـ Log Server مركزي (Promptly backed up) خصوصاً الـ External-facing technologies.
- ✅ **10.3.4 (Integrity Monitoring / FIM)**: لازم يكون فيه **File Integrity Monitoring** على الـ Audit Logs نفسها، عشان أي تغيير في الـ Logs الموجودة يطلع **Alert**.
- ✅ **10.4.1 (Daily Review)**: الـ Logs دي بتتراجع **يومياً** على الأقل:
  - كل الـ **Security Events**.
  - كل الـ **Logs** للـ System Components اللي بتخزن أو بتعالج أو بتبعت Cardholder Data (زي CDE).
  - كل الـ **Logs** للـ Critical System Components.
  - كل الـ **Logs** للـ Servers والـ Components اللي بتعمل Security Functions (زي IDS/IPS، Firewall، Authentication servers).
- ✅ **Retention (10.5.1)**: 12 شهر، ومنهم 3 شهور متاحة فوراً (online) للـ Analysis.
- المحاضر قال: الـ Hot Log (اللوج اللي لسه بيتكتب) لازم يتعامل معاه بحذر عشان ما يتعدلش.
- المحاضر قال: الـ Audit Log Review بيتعمل من **SOC** (الـ Tier 1 بيتابع الـ Shifts، Tier 2 بيتعامل مع الـ Investigation، Tier 3 بيعمل الـ Final Investigation).
- المحاضر قال: الـ Escalation ممكن يوصل للـ **CISO** لو الحدث كبير.
