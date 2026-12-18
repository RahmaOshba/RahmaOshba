# الاختصارات والمصطلحات (Glossary)

> ده قاموس بكل اختصار اتقال في التسجيلات. كل اختصار: الاسم الكامل بالإنجليزي، ومعناه بالعربي، وإزاي بيتقال في المحاضرة. ⚠ = المحاضر نطقه أو كتبه بشكل غلط أو مش متأكد منه، والشرح الصح معلّم.

## أ. الشهادات والمعايير
| الاختصار | الاسم الكامل | معناه بالعربي | إزاي اتقال في المحاضرة |
|---|---|---|---|
| PCI | Payment Card Industry | صناعة كروت الدفع | "البي سي اي" |
| PCI DSS | PCI Data Security Standard | معيار أمان بيانات كروت الدفع | "البي سي اي دي اس اس" |
| PCI PIN | PCI PIN Security Requirements | متطلبات أمان الـ PIN | "البي سي اي بن" |
| PCI PTS | PCI PIN Transaction Security | معيار أمان أجهزة الدفع (POI/PED) | "البي سي اي بي تي اس" |
| PCI 3DS | PCI 3-D Secure Core Security Standard | معيار أمان مكونات 3DS | "البي سي اي 3DS" |
| PCI SSC | PCI Security Standards Council | الجهة اللي بتكتب المعايير | "الكونسل" |
| QSA | Qualified Security Assessor | شركة/شخص معتمد بيعمل الـ Assessment | "الكيو اس اي" |
| ISA | Internal Security Assessor | موظف داخلي معتمد من PCI | "الاي اس اي" |
| ASV | Approved Scanning Vendor | شركة معتمدة لعمل الـ External Scan | "الاي اس في" |
| ROC | Report on Compliance | التقرير الكامل للـ Assessment | "الروك" |
| AOC | Attestation of Compliance | شهادة الامتثال (التوقيع الرسمي) | "الاي او سي" |
| SAQ | Self-Assessment Questionnaire | استبيان التقييم الذاتي (للـ Merchants الصغيرة) | "الساك" |
| CCW | Compensating Control Worksheet | ورقة الـ Compensating Control | "الكومبنسيتنج ورك شيت" |
| TRA | Targeted Risk Analysis | تحليل المخاطر الموجهة (لما الـ Requirement يكون فيه مرونة) | "التارجت ريسك اناليسيس" |
| CVE/CVSS | Common Vulnerabilities / Common Vulnerability Scoring System | تصنيف الـ Vulnerabilities بالرقم | "السي في اي" / "السي في اس اس" |
| AUP | Acceptable Use Policy | سياسة الاستخدام المقبول | "الاي يو بي" |
| TPSP | Third-Party Service Provider | مزود خدمة خارجي | "السيرفيس بروفايدر" |
| CISO | Chief Information Security Officer | مدير أمن المعلومات | "السيزو" |

## ب. البيانات والتشفير
| الاختصار | الاسم الكامل | معناه | إزاي اتقال |
|---|---|---|---|
| PAN | Primary Account Number | رقم الكارت الكامل (16 رقم غالبًا) | "البان" |
| BIN | Bank Identification Number | أول 6 أرقام من الكارت، بتحدد البنك | "البن" / "البين" |
| CVV / CVC / CVV2 | Card Verification Value / Code | رقم الحماية الـ 3 أو 4 أرقام في ظهر الكارت | "السي في في" |
| PVV | PIN Verification Value | قيمة بتتحسب من الـ PIN عشان التحقق | "البي في في" |
| PIN | Personal Identification Number | الرقم السري | "البين" / "البن" (غلط في النطق) |
| PIN Block | — | الـ PIN متشفر مع الـ PAN في بلوك واحد | "البين بلوك" |
| SAD | Sensitive Authentication Data | بيانات التحقق الحساسة (CVV، PIN Block، Track) | "السنسيتيف أوثنتيكيشن داتا" |
| CHD | Cardholder Data | داتا صاحب الكارت (PAN + الاسم + الـ Expiry) | "الكارد هولدر داتا" |
| SCD | Sensitive Card Data | الداتا الحساسة للكارت | — |
| Track 1 / Track 2 | Magnetic Stripe Tracks | الشريط المغناطيسي للكارت | "التراك 1 / التراك 2" |
| Service Code | — | 3 أرقام في Track 2 بتوضح نوع الكارت وقيوده | "السيرفيس كود" |
| Expiry | — | تاريخ انتهاء الكارت | "الاكسبيري ديت" |
| KCV | Key Check Value | بصمة قصيرة للمفتاح بتتأكد إنه صح من غير ما تكشفه | "الكي تشيك فاليو" |
| KEK | Key Encryption Key | مفتاح بيشفر مفاتيح تانية | "الكي انكريبشن كي" |
| DEK | Data Encryption Key | مفتاح بيشفر الداتا | "داتا انكريبشن كي" |
| KMC | Key Management Card / Master Personalization Key | المفتاح الأم للـ Personalization | "الـ KMC" |
| LMK | Local Master Key | المفتاح الجذري جوه الـ HSM | "اللوكال ماستر كي" |
| TMK | Terminal Master Key | مفتاح الجهاز (الـ ATM/POS) | "التيرمينال ماستر كي" |
| TPK / PEK | Terminal PIN Key / PIN Encryption Key | مفتاح تشفير الـ PIN | "البين انكريبشن كي" |
| ZMK / ZPK | Zone Master / PIN Key | مفاتيح بين البنوك | — |
| BDK / IPEK / KSN | Base Derivation Key / Initial PIN Encryption Key / Key Serial Number | عناصر DUKPT | "ال DUKPT" |
| DUKPT | Derived Unique Key Per Transaction | مفتاح مختلف لكل ترانزاكشن | "الدوكبت" |
| HSM | Hardware Security Module | جهاز تشفير آمن | "الاتش اس ام" |
| LMK/TMK/PVK | — | مفاتيح داخل الـ HSM | — |
| RKL | Remote Key Loading | تحميل المفاتيح عن بُعد | "الـ RKL" |
| KLD / KIF | Key Loading Device / Key Injection Facility | جهاز تحميل المفاتيح / مكان حقنها | — |
| CA / RA | Certificate Authority / Registration Authority | جهة إصدار الشهادات / جهة التسجيل | — |
| PKI | Public Key Infrastructure | البنية التحتية للمفاتيح العامة | "البي كي اي" |
| TLS | Transport Layer Security | بروتوكول تشفير الاتصال (HTTPS) | "تي ال اس" |
| SSL | Secure Sockets Layer | نسخة قديمة وغير آمنة من TLS | "اس اس اس" |
| TDE | Transparent Data Encryption | تشفير الداتابيز كلها بشكل شفاف | "تي دي اي" |
| DLP | Data Loss Prevention | منع تسريب الداتا | "الدي ال بي" |
| FIM | File Integrity Monitoring | مراقبة سلامة الملفات | "الـ FIM" |
| AES | Advanced Encryption Standard | تشفير متماثل قوي (128/256) | "اي اي اس" |
| RSA | Rivest Shamir Adleman | تشفير غير متماثل بمفتاحين | "ار اس اي" |
| ECC | Elliptic Curve Cryptography | تشفير بمنحنيات إهليلجية | "اي سي سي" |
| TDEA / 3DES | Triple Data Encryption Algorithm | تشفير قديم (ممنوع للجديد) | "تريبل دي إس" |
| SHA-256 | Secure Hash Algorithm | دالة هاش قوية | "شا 256" |
| HMAC | Hash-based Message Authentication Code | هاش بمفتاح للتحقق من السلامة | — |
| GCM | Galois/Counter Mode | طريقة تشفير مع تحقق من السلامة | "جي سي ام" |
| ISO 8583 | — | معيار رسائل الترانزاكشنات المالية | "الـ ISO" |
| ISO 9564 | — | معيار أمان الـ PIN | — |

## ج. الشبكات والأمن
| الاختصار | الاسم الكامل | معناه | إزاي اتقال |
|---|---|---|---|
| CDE | Cardholder Data Environment | البيئة اللي فيها داتا الكارت (الـ Scope) | "السي دي اي" |
| NSC | Network Security Control | أي جهاز تحكم في الشبكة (FW/Router/Switch) | "النتورك سيكيورتي كنترول" |
| FW | Firewall | جدار الحماية | "الفايروول" |
| WAF | Web Application Firewall | جدار حماية للتطبيقات على الويب | "الواف" |
| IPS / IDS | Intrusion Prevention/Detection System | نظام منع/كشف الاختراق | "الاي بي اس / الاي دي اس" |
| SIEM | Security Information & Event Management | نظام تجميع ومراقبة الـ Logs والـ Alerts | "السيم" |
| SOC | Security Operations Center | مركز مراقبة الأمن 24/7 | "السوك" |
| DMZ | Demilitarized Zone | منطقة وسيطة بين الإنترنت والشبكة الداخلية | "الـ DMZ" |
| VLAN | Virtual LAN | شبكة افتراضية للفصل | "الفي لان" |
| LAN / WAN | Local/Wide Area Network | الشبكة المحلية / الواسعة | — |
| VPN | Virtual Private Network | شبكة خاصة افتراضية مشفرة | "الفي بي ان" |
| IPsec | IP Security | بروتوكول VPN | "الاي بي سيك" |
| NAT | Network Address Translation | تحويل الـ IP الداخلي لخارجي | "ناط" |
| ACL | Access Control List | قائمة صلاحيات | "الاكسس ليست" |
| DNS / DHCP / NTP | Domain Name / Dynamic Host Config / Network Time Protocol | خدمات الشبكة الأساسية | "الدي ان اس" / "الدي اتش سي بي" / "ان تي بي" |
| SNMP | Simple Network Management Protocol | بروتوكول إدارة الأجهزة (v3 آمن) | "اس ان ام بي" |
| FTP / FTPS / SFTP | File Transfer Protocol | نقل الملفات (FTPS = مشفر بـ TLS) | "اف تي بي" |
| SSH | Secure Shell | دخول آمن على السيرفر | "اس اس اتش" |
| RDP | Remote Desktop Protocol | دخول سطح المكتب عن بعد (Windows) | "الـ RDP" |
| HTTP / HTTPS | Hypertext Transfer Protocol (Secure) | بروتوكول الويب | — |
| MQ | Message Queue | طابور رسائل بين الأنظمة | "الـ MQ" |
| EDR / AV | Endpoint Detection & Response / Antivirus | حماية الأجهزة من الفيروسات | "الاي دي آر / الانتي فايروس" |
| PAM | Privileged Access Management | إدارة صلاحيات الـ Admin | "البام" |
| IAM | Identity and Access Management | إدارة الهوية والصلاحيات | "الـ IAM" |
| MFA / 2FA | Multi-Factor / Two-Factor Authentication | مصادقة متعددة العوامل | "الـ MFA" |
| OTP | One-Time Password | باسورد لمرة واحدة | "الـ OTP" |
| LDAP / LDAPS | Lightweight Directory Access Protocol | بروتوكول الدليل (389 عادي، 636 مشفر) | "اللدap" |
| AD | Active Directory | دليل المستخدمين عند Microsoft | "الاكتيف دايركتوري" |
| SSO | Single Sign-On | دخول واحد لكل الأنظمة | "السنجل ساين أون" |
| RADIUS / TACACS+ | — | بروتوكولات مصادقة للأجهزة | — |
| Zero-Day | — | ثغرة جديدة لسه مفيش لها Patch | "زيرو داي" |
| IoC | Indicator of Compromise | مؤشر اختراق | — |
| CMS | Card Management System | نظام إدارة الكروت (إصدار، Block، Limits) | "الكارد مانجمنت سيستم" |
| CMS (بالمعنى الثاني) | Content Management System | ⚠ مش المقصود هنا | — |
| EOD | End of Day | نهاية اليوم (الـ Settlement) | "اند اوف داي" |

## د. الكروت والمدفوعات
| الاختصار | الاسم الكامل | معناه | إزاي اتقال |
|---|---|---|---|
| POS | Point of Sale | جهاز نقطة البيع عند التاجر | "البوينت اوف سيل" |
| ATM | Automated Teller Machine | ماكينة الصراف | "الاي تي ام" |
| POI / PED | Point of Interaction / PIN Entry Device | أي جهاز بيتعامل مع الكارت | "البي او اي" |
| EPP | Encrypting PIN Pad | لوحة إدخال PIN مشفرة (جزء من جهاز) | "الاي بي بي" |
| EMV | Europay Mastercard Visa | معيار كروت الشيب | "الـ EMV" |
| NFC | Near Field Communication | تقنية الدفع بالقرب (Tap) | "ان اف سي" |
| CNP / CP | Card Not Present / Card Present | الكارت مش موجود / موجود | "كارد نوت بريزنت" |
| E-commerce | — | التجارة الإلكترونية | "الاي كوميرس" |
| MOTO | Mail Order / Telephone Order | طلب بالبريد أو التليفون | "الموتو" |
| PG / PGW | Payment Gateway | بوابة الدفع | "البيمنت جيت واي" |
| Acquirer | Acquiring Bank | البنك اللي عنده التاجر | "الاكوايرر" |
| Issuer | Issuing Bank | البنك اللي أصدر الكارت | "الإيشور" |
| Scheme | Card Scheme (Visa/MC/Amex/JCB/Discover) | شركة الكروت العالمية | "السكيم" |
| Domestic Switch | Domestic Switching Network | شبكة الكروت المحلية (في مصر: ميزة/Meeza) | "الدوميستيك سويتش" |
| Switch | Payment Switch | الموزع الذي يوجه الترانزاكشنات | "السويتش" |
| Core Banking | Core Banking System | النظام المحاسبي الرئيسي للبنك | "الكور بانكينج" |
| Ledger | General Ledger | دفتر الحسابات | "الليدجر" |
| Authorization | — | الموافقة على الترانزاكشن (فحص الرصيد) | "الاوثرايزيشن" |
| Authentication | — | إثبات هوية المستخدم (3DS OTP مثلًا) | "الاوثنتيكيشن" |
| Clearing | — | المقاصة (تبادل تفاصيل الترانزاكشنات) | "الكليرنج" |
| Settlement | — | التسوية (تحويل الفلوس فعليًا) | "السيتلمنت" |
| Reconciliation | — | المطابقة بين ملفين | "الريكونسيليشن" |
| Chargeback | — | رد مبلغ للعميل (شكوى) | "الشارج باك" |
| Dispute | — | اعتراض على ترانزاكشن | "الديسبيوت" |
| Fraud | — | احتيال | "الفراود" |
| Issuance | — | إصدار الكارت | "الإشوانس" |
| Activation | — | تفعيل الكارت | "الأكتيفيشن" |
| Personalization | — | ربط بيانات العميل بالكارت | "البيرسوناليزيشن" |
| Pre-personalization | — | تجهيز الشيب قبل بيانات العميل | "البري بيرسوناليزيشن" |
| Embossing | — | الطباعة البارزة على الكارت | "الامبوزنج" |
| Tokenization | — | استبدال الـ PAN بـ Token | "التوكنايزيشن" |
| Token | — | بديل للرقم الحقيقي للكارت | "التوكن" |
| DAN | Device Account Number | رقم الكارت على الجهاز (Apple Pay) | — |
| TSP | Token Service Provider | مزود خدمة الـ Tokens | — |
| CVM | Cardholder Verification Method | طريقة تحقق صاحب الكارت (PIN/توقيع) | — |
| ARQC | Application Request Cryptogram | تشفير بيتعمل في الشيب لكل ترانزاكشن | "ARQC" |
| EBC | Egyptian Banking Company ⚠ | ⚠ اسم الشبكة اللي اتقال في التسجيل (Meeza portal) — محتاج تأكيد | — |

## هـ. الـ 3DS
| الاختصار | الاسم الكامل | معناه | إزاي اتقال |
|---|---|---|---|
| 3DS / 3-D Secure | 3 Domain Secure | بروتوكول التحقق الإلكتروني للدفع | "الـ 3DS" |
| 3DS Client / Requestor | — | المتصفح أو التطبيق اللي بيبدأ الدفع | "3DS client" |
| 3DS Server | — | السيرفر اللي بيرسل ريكوست الـ Authentication | "3DS Server" |
| DS | Directory Server | سيرفر الـ Scheme اللي بيوجه الريكوست | "الدي اس" |
| ACS | Access Control Server | سيرفر الـ Issuer اللي بيعمل الـ Authentication | "الاي سي اس" |
| AReq / ARes | Authentication Request / Response | رسالة طلب ورد الـ Authentication | "A-Req" / "A-Res" |
| CReq / CRes | Challenge Request / Response | طلب ورد التحدي (OTP) | "C-Req" |
| RReq / RRes | Results Request / Response | نتيجة الـ Authentication | "R-Req" |
| PReq / PRes | Preparation Request / Response | طلب ورد تحضير قائمة الـ Card Ranges | "P-Req" |
| Frictionless | — | Authentication من غير OTP | "فريكشنليس" |
| Challenge | — | Authentication بـ OTP | "تشالنج" |
| RBA | Risk-Based Authentication | المصادقة حسب مستوى الخطورة | "الـ RBA" |
| Card Range | — | نطاق أرقام BIN بتاع البنك | "الكارد رينج" |
| Y / N / U / A / R | Result Codes | نتائج الـ Authentication | — |

## و. الـ IT والـ Operations
| الاختصار | الاسم الكامل | معناه |
|---|---|---|
| OS | Operating System | نظام التشغيل |
| AIX / HP-UX / Solaris | — | أنظمة Unix (IBM / HP / Oracle) |
| AS/400 (IBM i) | — | نظام IBM قديم للـ Business |
| z/OS | — | نظام Mainframe من IBM |
| HP NonStop | — | نظام لا يتوقف (Fault-tolerant) |
| DB2 | — | قاعدة بيانات IBM |
| MS-SQL | Microsoft SQL Server | قاعدة بيانات Microsoft |
| Oracle DBA | — | مدير قاعدة بيانات Oracle |
| CIS Benchmark | Center for Internet Security | معايير Hardening المعروفة |
| NIST | National Institute of Standards and Technology | معهد المعايير الأمريكي |
| FIPS 140-2/3 | Federal Information Processing Standard | معيار تقييم أجهزة التشفير |
| SOC 1 / SOC 2 | — | تقارير Assurance (ليست PCI) |
| VA | Vulnerability Assessment | تقييم الثغرات |
| SAST / DAST | Static / Dynamic Application Security Testing | اختبار الكود (بدون تشغيل / وقت التشغيل) |
| OWASP | Open Web Application Security Project | مرجع أمان تطبيقات الويب |
| QA / UAT | Quality Assurance / User Acceptance Testing | ضمان الجودة / اختبار القبول |
| CR | Change Request | طلب تغيير |
| RACI | Responsible, Accountable, Consulted, Informed | مصفوفة المسؤوليات |
| TRA | — (انظر أعلاه) | — |
| BCM / BCP / DR | Business Continuity Management / Plan / Disaster Recovery | استمرارية الأعمال / التعافي من الكوارث |
| RTO / RPO | Recovery Time / Point Objective | زمن التعافي / نقطة الاسترجاع |
| IR | Incident Response | الاستجابة للحوادث |
| CIA | Confidentiality, Integrity, Availability | السرية، السلامة، التوافر |
| AAA | Authentication, Authorization, Accounting | إثبات الهوية، الصلاحيات، التسجيل |
| PII | Personally Identifiable Information | المعلومات الشخصية المعرّفة |

## ز. مصطلحات الـ Assessment
| المصطلح | معناه |
|---|---|
| Scope | نطاق التقييم (الأنظمة اللي عليها PCI) |
| Out-of-Scope | خارج النطاق |
| Connected-to | متوصل بالـ CDE بس مش فيه داتا |
| Segmentation | تقسيم الشبكة عشان يتعزل الـ CDE |
| Sampling | أخذ عينة بدل فحص الكل |
| Evidence | الدليل (سكرين، ملف، إفادة) |
| Finding | الملاحظة/المخالفة اللي بيكتبها المقيّم |
| Non-Compliant / Compliant / N/A / Not Tested | حالات الامتثال |
| Customized Approach | طريقة مختلفة توصل لنفس الهدف، بتتطلب TRA |
| Defined Approach | تطبيق المعيار زي ما هو مكتوب |
| Compensating Control | بديل مؤقت لما المعيار مش ممكن يتطبق |
| Business Justification | مبرر العمل |
| Shared Responsibility | تقسيم المسؤولية بين الـ Entity وال Cloud Provider |
| Hardening | تأمين الإعدادات الافتراضية للسيستم |
| Patch | تحديث أمني |
| Retention | مدة الاحتفاظ بالداتا |
| Disposal / Destruction | الإتلاف |
| Dual Control | تحكم ثنائي (لازم اتنين) |
| Split Knowledge | معرفة مقسمة (كل واحد يعرف جزء) |
| Key Ceremony | حفل إنشاء المفاتيح بحضور شهود |
| Custodian | حامل جزء من المفتاح |
| Cryptoperiod | الفترة اللي المفتاح بيتستخدم فيها |
