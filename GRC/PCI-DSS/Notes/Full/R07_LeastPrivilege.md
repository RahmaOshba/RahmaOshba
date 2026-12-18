# R07 — Requirement 7: تقييد الوصول للداتا والـ Systems بناءً على الحاجة (Need to Know / Least Privilege)

> ⚠ = محتاج تأكيد أو التفريغ فيه غلط محتمل. ✅ = أرقام/نص متراجعة في PCI DSS v4.0.1 (7.2.1 = Access control model، والـ 7.x تفصيلها).
> المصادر: Req7_LeastPrivilege_AccessControl ✅، Req7_SSO_LDAP_NeedToKnow ✅.

## 7.1 — الفكرة: Least Privilege (أقل صلاحية ممكنة)
- المحاضر شرح إن الوصول مش بيتحدد بالـ Default بس؛ الـ Default (زي Active Directory user وEmail وTeams) بيتدى لكل موظف، والـ **Role** بيضيف صلاحيات زيادة حسب شغله.
- ✅ الـ Access لازم يتحدد **حسب الـ Job Function / Job Responsibility** (وظيفة الشخص)، مش حسب الأقدمية أو العلاقات.
  - مثال: DBA على Oracle **مش** المفروض يبقى عنده Admin على الـ Firewall.
  - مثال: مسؤول الـ Oracle مش عنده صلاحية على SQL Server، ومسؤول SQL Server مش عنده صلاحية على Oracle، والمدير (Manager) بيبقى عنده Super Admin على الاتنين **بحكم منصبه** (Job-related).
- المحاضر قال: الـ **Super User / Super Admin** بيبقى عنده كل الـ Permissions (Configuration، Create Admin، Export Config). الـ Admin بيقدر ياخد Action ويعمل Users؛ الـ Read-Only بيشوف بس.
- ⚠ ملحوظة المحاضر: كل System مختلف في الـ Hierarchy (فيه أنظمة مفيهاش Super Admin، وفيه Admin وبعدين Users وRead-only).

## 7.2 — الـ Access Control Model و Policy (7.1.1 و7.2.1)
- ✅ **7.2.1**: لازم يتعرف **Access Control Model** (نموذج التحكم في الوصول) مناسب للـ Entity — المحاضر ذكر إنه بيتحدد على **Business Needs** (مثلاً لو Cloud Company: الصلاحيات تتوزع على AWS/Azure/Agent).
- ✅ **7.1.1**: Policy & Procedures مكتوبين.
- ✅ **Access Request (طلب الصلاحية)**: كل طلب لازم يتعمل بـ Submission رسمي (Access Request Form)، ويتوافق عليه **Authorized Personnel** (زي المدير المباشر أو Owner للـ System).
- المحاضر قال: "الـ Access بتتحدد في البوليسي والـ Roles & Responsibilities Matrix" — وده بيشمل إزاي كل Role بتتدي صلاحياتها.
- المحاضر قال إن الـ 12 Policy (من Req 1 لـ 12) ممكن يتجمعوا في Document واحد أو يتفصلوا.

## 7.3 — Roles & Responsibilities Matrix (RACI)
- ✅ لازم يبقى فيه Matrix بيوضح: كل Role، إيه الـ Access اللي عنده، ومين بيوافق عليه.
- المحاضر قال: الـ Matrix ده هو الدليل اللي الـ Assessor بيطلبه.

## 7.4 — User Access Review (مراجعة الصلاحيات)
- ✅ (المحاضر: 6 شهور في الـ Requirement، بس بياخدها **4 مرات في السنة** لأنه بيكونفيرم Requirement تانية — ⚠ تفسير المحاضر).
- الـ Review بيتعمل عشان:
  - يتأكد إن الـ Access اللي اتعطت هي فعلاً مطلوبة.
  - يتأكد إن الـ Password Expiry (90 يوم) شغال.
  - يتأكد إن الـ Accounts غير المستخدمة اتقفلت أو اتشالت.
- ✅ **Emergency Access / Temporary Elevation**: لو الشخص اتاخد له Access مؤقت (Emergency)، لازم يتشال بعد الانتهاء، والـ Review بيكتشف أي **Unnecessary Access** لو اتنسي.
- المحاضر قال: الـ Review بيتعمل بـ **Evidence** (Screenshot أو Export من الـ AD/Systems).

## 7.5 — Third-party / Vendor Users (المستخدمين الخارجيين)
- ✅ الـ Vendor / Third-party user بياخد **Access محدود بوقت (Limited Time)** ولـ Purpose محدد.
- المحاضر شرح الـ **Testers**:
  - **White Box**: الـ Tester بيعرف كل حاجة (IP List، Architecture)؛ بيتعمل له Whitelist للـ IPs.
  - **Gray Box**: بيتعمل له User Name وPassword بس.
  - **Black Box**: مش بيعرف أي حاجة إلا الـ Public IP (زي المهاجم الخارجي).
- ✅ الـ Vendor Account لازم يتعمل له **Time-limited** ويتعمل له Disable بعد الاختبار.
- المحاضر قال: **Vendor Access** بيتراجع كل **3 شهور**.

## 7.6 — Application و Data Access (تحديد الصلاحيات على الداتا)
- المحاضر قال: لازم أحدد الـ **Repositories** اللي بتخزن داتا: Database، Excel، Application، File Server.
- ✅ **Restrict Access**: الداتا اللي فيها PAN لازم تتحدد صلاحيات الوصول ليها بالتفصيل.
- المحاضر شرح إزاي: الـ **Application Access** بيتحكم فيه بـ **Role-based Access Control (RBAC)** — كل Role له Permissions محددة.
- ✅ الـ **Database Access**: بيتقيد بـ Roles وبالجداول (Table-level) اللي الشخص محتاجها بس.
- المحاضر قال: ✅ لو فيه File فيه رقم كارت → لازم يبقى Access Restricted ومتوثق.

## 7.7 — الـ Access Control Systems (مركزية)
- المحاضر شرح إن الـ Access Control System بيتعمل بـ:
  - **Active Directory (AD)**: مركزي للـ Users والـ Groups، وبيتعمله Policy (Password, Lockout).
  - **LDAP**: البروتوكول اللي AD بيكلم بيه. ⚠ المحاضر قال: LDAP port 389 (غير مشفر) و LDAPS port 636 (مشفر).
  - **PAM (Privileged Access Management)**: بيدير الـ Privileged Accounts (Admin) ويسجل كل حاجة بيعملها الـ Admin.
  - **RADIUS / TACACS+**: للـ Network Devices.
  - **SSO (Single Sign-On)**: مرة واحدة تدخل وتوصل لكل الـ Applications؛ مثال: Kerberos، SAML.
- ✅ الـ **SSO** بيتعامل معاه كـ Access Control System لو بيغطي كل الـ System Components.

## 7.8 — Default Deny (Deny All)
- ✅ القاعدة: **Deny by default** — أي حد مش مذكور في الجروب ممنوع.
- المحاضر شرح بالـ Firewall: Deny All الأول، وبعدين بتفتح اللي محتاجه بس.
- المحاضر شرح إن الـ **Group-based Access**: كل Group ليه Policy (Database Group، Network Group، Application Group، Infosec Group، Management Group)، والـ User بيتضاف للـ Group المناسبة.

## 7.9 — Password Expiry (مثال)
- ✅ الـ Password بيتغير كل 90 يوم (المحاضر قال كده؛ ⚠ الـ PDF بيقول مش أكتر من 90 يوم لو ده الـ Control، والـ Requirement 8.3.9).
- بعد 90 يوم بدون Login → الـ Account بيتعمل له Disable.

## 7.10 — ملخص سريع
1. Access حسب Job Function (مش الأقدمية).
2. Deny by default؛ Groups/Roles محددة.
3. Access Request رسمي وموافق عليه.
4. Review كل 3 شهور (مع Evidence).
5. Vendor Access محدود بوقت ومتراجع.
6. Super Admin محدود وموثق.
7. AD/LDAP/PAM/SSO مركزية، وبتتعمل لها Policy موحدة.
