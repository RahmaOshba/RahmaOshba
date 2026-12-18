# ملخص المحاضر — نظرة عامة على Requirements 5 لـ 12 (تسجيلات Overview)

> ده تلخيص لتسجيلات "Requirements 5 to 12 Overview" و"Req4to12 Overview". الكلام ده المحاضر بيقوله كمراجعة سريعة، والتفاصيل كاملة موجودة في ملفات R05 لـ R12.

## Requirement 5 (Malware)
- Anti-malware على كل الـ Components، ويتحدث، وبيعمل Scan دوري، ومعاه Real-time/Periodic scan، والـ Components اللي مش At Risk بتتوثق بتقييم دوري.
- فيه حاجتين لازم يبقوا موجودين: **Live Scan** و**Periodic Scan**، ويتكتبوا في الـ TRA.
- الـ **File Integrity Monitoring** بيعمل Alert لو حد غيّر ملف.

## Requirement 6 (Secure Development & Patching)
- ثلاث حاجات: **Development** (Secure Code Review، Lifecycle)، **Patching** (Critical خلال شهر)، **Change Management**.

## Requirement 7 (Access)
- Access Review: الـ Requirement بيطلب 6 شهور، والمحاضر بيعملها 4 مرات (كل 3 شهور) عشان يغطي Requirements تانية.
- كلها Policies و Matrix للـ Roles.

## Requirement 8 (Identity & Auth)
- Password policy (12 حرف، history 4، expiry حسب TRA — 90 يوم لو Password only، lockout 10 محاولات، idle 15 دقيقة).
- MFA على كل Non-console access للـ CDE وعلى Remote access.
- الـ Interactive accounts محكومة.

## Requirement 9 (Physical)
- Physical access للأماكن الحساسة + Visitor log + Badge + Escort.
- Media مؤمن + Inventory كل 12 شهر + Destruction مسجلة.
- POI devices: List + Inspection + Training + Wireless scan.

## Requirement 10 (Logs)
- Audit logs enabled على كل الـ Components، Logs مركزية، Daily review بالـ 3 شيفتات (SOC 24/7)، Retention 12 شهر (3 شهور online).
- Logs محمية من التعديل (FIM على الـ Logs نفسها).
- NTP مركزي بـ Pair، UTC، والـ Time settings محمية.
- Failures للـ Critical controls لازم تتعالج بـ Ticket.

## Requirement 11 (Testing)
- Internal scan كل Quarter (Authenticated) مع Rescan لحد ما High/Critical يتحلوا (4 Reports في السنة).
- External ASV scan كل Quarter.
- Pentest Internal وExternal كل سنة (ومرتين لو Service Provider).
- Segmentation Pentest كل سنة وبعد أي تغيير (مرتين لو SP).
- Wireless scan (Rogue AP) + Change/Tamper detection (Weekly).

## Requirement 12 (Policies)
- Information Security Policy موثقة، معتمدة، ومتراجعة كل سنة.
- Acceptable Use Policy + Approved software list.
- TRA موثق لكل Customized requirement، ومتراجع كل سنة.
- Responsibilities (CISO) + Charter + Executive accountability.
- TPSP: List + Agreement + AOC + Annual monitoring.
- Awareness: Induction + سنوي + Acknowledgment.
- IR Plan موثق ومختبر.
- Scope موثق ومتراجع كل سنة (12.5.2).
