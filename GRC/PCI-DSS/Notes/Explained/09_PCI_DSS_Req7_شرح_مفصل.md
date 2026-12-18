# PCI DSS — Requirement 7: تقييد الوصول للداتا والـ Systems بناءً على الحاجة (Restrict Access by Business Need-to-Know) — شرح مفصل

> **المصادر:** `PCI_Recording_Req7_LeastPrivilege_AccessControl`، `PCI_Recording_Req7_SSO_LDAP_NeedToKnow`.
> **الأسلوب:** "المحاضر قال" = كلام المحاضر مرتب. "معناه بالظبط" = شرح المصطلح. ⚠ = محتاج تأكيد أو التفريغ فيه غلط أو المحاضر متناقض. ✅ = متأكد من نص PCI DSS v4.0.1 (الأرقام 7.1.1، 7.2.1 لـ 7.2.6، 7.3.1 لـ 7.3.3 اتأكدت).

---

## 7.1 — المقدمة: Least Privilege (أقل صلاحية) و Need-to-Know (الحاجة للمعرفة)

### المحاضر قال
- في الـ Least privilege، المستخدم ما بياخدش **Access بالـ Default بس**، بياخد صلاحيات حسب **الـ Role** بتاعه كمان.
- مثال المحاضر: **موظف جديد (New hire)** بياخد **Default access**: Active Directory user عشان يفتح اللابتوب، وإيميل، وTeams.
- بعد كده، حسب شغله: "أنا راجل Application، فباخد Access على الـ Application اللي هشتغل عليه. أنا راجل Database، فباخد Admin access على الـ Database".
- المحاضر قال: "الـ Requirement 7 بيتكلم عن إيه الـ Access اللي كل واحد يبقى ليه".

### معناه بالظبط
- **Least privilege**: إن كل واحد ياخد أقل صلاحية محتاجها عشان يشتغل، ولا أكتر.
- **Need-to-know**: إن الداتا بتتعرض للشخص اللي محتاجها في شغله بس.
- **Default access**: الصلاحيات الأساسية اللي بتيجي مع أي موظف.
- **Role-based access (RBAC)**: الصلاحيات بتتحدد حسب الـ Role (الدور) مش حسب الشخص.

---

## 7.2 — الـ Policy و الـ Access Control Model (7.1.1، 7.2.1)

### المحاضر قال
- لازم يكون فيه **Policy** مكتوبة للـ Access control.
- الـ Policy بتحدد:
  1. **Access request** (طلب الصلاحية): إزاي الطلب بيتقدم؟ بـ Form رسمي؟
  2. **Approval** (الموافقة): مين اللي يوافق؟
  3. **Review frequency** (تكرار المراجعة): الـ User Review كل قد إيه؟
  4. **Password policy**: الباسورد بيتغير كل قد إيه؟ (المحاضر قال 90 يوم).
  5. **Account management**: إزاي الـ account يتعمل ويتقفل؟
- المحاضر قال: "الـ Access control model لازم يتعرف (Defined)، ويكون مناسب للـ Business بتاع الـ Entity".
- المحاضر مثال: "لو شركة Cloud، الـ Access لازم يتعمل على AWS وAzure وكل الـ Cloud platforms بتاعتها".
- المحاضر قال: "الـ Policy ممكن تكون Document واحد يغطي الـ 12 Requirement، أو كل Requirement في Document لوحده".

### معناه بالظبط
- ✅ **7.1.1**: "All security policies and operational procedures that are identified in Requirement 7 are documented, kept up to date, in use, and known to all affected parties."
- ✅ **7.2.1**: "An access control model is defined and includes granting access as follows: appropriate access depending on the entity's business and access needs, and access to system components and data resources that is based on users' job classification and functions, and least privileges necessary to perform job responsibilities."
- **Access control model**: الطريقة اللي البنك بيتحكم بيها في الصلاحيات (زي RBAC أو ABAC).
- **Business and access needs**: الاحتياجات الفعلية للشغل.

---

## 7.3 — Job Function (الوظيفة) و الـ Privilege

### المحاضر قال
- **الـ Access لازم يتحدد حسب الـ Job function**. المحاضر قال: "DBA على Oracle مش المفروض يبقى عنده Access على الـ Firewall، ده مش متعلق بوظيفته".
- المحاضر شرح **Hierarchy** (التسلسل الهرمي): الـ DBA على Oracle عنده صلاحيات على Oracle بس. الـ DBA على SQL Server عنده صلاحيات على SQL Server بس. **المدير** اللي فوقهم (ممكن يكون ليه Super admin على الاتنين) بحكم الـ **Responsibility** بتاعه.
- المحاضر قال: "الـ Responsibility matrix (مصفوفة المسؤوليات) بتوضح كل Role وإيه الـ access اللي له".
- المحاضر شرح **Super user / Super admin**: الصلاحية الكاملة على السيستم (Config، Create admin، Export config، Delete). المحاضر قال: "الـ Super admin دايماً بيكون التوب بتاع الـ privileges".
- المحاضر قال: "في سيستمز مفيهاش Super admin أصلاً، فيها Admin وUsers وRead-only".

### معناه بالظبط
- **Privileged user**: مستخدم عنده صلاحيات زيادة (Admin، Root، DBA).
- **Super admin**: أعلى صلاحية في النظام.
- **Read-only**: الشخص يشوف بس ومايقدرش يغير.
- **Responsibility matrix (RACI)**: جدول بيحدد مين مسؤول عن إيه.
- ✅ **7.2.2**: "Access is assigned to users, including privileged users, based on job classification and function, and least privileges necessary."

---

## 7.4 — Access Request و Approval

### المحاضر قال
- كل طلب صلاحية لازم يتعمل **Submission** (طلب رسمي) زي Form.
- الـ Approval (الموافقة) لازم تكون من **Authorized personnel** (المدير المباشر أو Owner للـ System).
- المحاضر قال: "الـ Approval لازم يكون **مكتوب** ومتوثق، مش شفهي".
- المحاضر قال: "حتى الـ Privileged access لازم يتوافق عليه بشكل منفصل".
- المحاضر قال: "لو الصلاحية مؤقتة (Emergency)، لازم يبقى فيها **Time limit** وتتشال بعد ما الطوارئ تخلص".

### معناه بالظبط
- ✅ **7.2.3**: "Required privileges are approved by authorized personnel."
- **Emergency access (صلاحية الطوارئ)**: صلاحية مؤقتة بتتعطى في حالة طارئة وبتتشال بعدها.
- **Approval trail (سجل الموافقات)**: الدليل إن الموافقة اتعملت.

---

## 7.5 — User Access Review (مراجعة الصلاحيات)

### المحاضر قال
- الـ **User access review** لازم يتعمل **كل 6 شهور** (حسب الـ PDF)، والمحاضر بيعمله **كل 3 شهور (كوارتر)** عشان يغطي كذا Requirement مع بعض (زي الـ Password expiry والـ Inactive accounts).
- الـ Review بيتأكد من:
  - إن الصلاحية لسه محتاجها الشخص.
  - إن مفيش صلاحيات زيادة (Unnecessary access).
  - إن الـ Account غير المستخدم (Inactive) اتقفل.
- المحاضر قال: "لو شخص اخد صلاحية Emergency ونسيها، الـ Review هيكتشفها كـ Unnecessary access".
- المحاضر قال: "الـ Review لازم يكون بـ Evidence (دليل) زي Screenshot أو Export من الـ AD".

### معناه بالظبط
- ✅ **7.2.4**: "All user accounts and related access privileges, including third-party/vendor accounts, are reviewed at least once every six months to confirm access is appropriate." ⚠ المحاضر قال إن الـ review بيتعمل كل 3 شهور كإجراء أعلى.
- **Inactive account**: حساب ما اتستخدمش لفترة (⚠ المحاضر ذكر 90 يوم، والمعيار في 8.2.6 بيقول 90 يوم).
- **Unnecessary access**: صلاحية مش محتاجها الشخص.

---

## 7.6 — Third-party و Vendor Access (المستخدمين الخارجيين)

### المحاضر قال
- الـ **Vendor account** لازم يتعمله **Time-limited access** (صلاحية بوقت محدد) ولـ **Purpose** محدد.
- المحاضر شرح **أنواع الـ Testers**:
  - **White box**: الـ Tester عارف كل حاجة (IP list، Architecture). بيتعمل له **Whitelist** للـ IPs.
  - **Gray box**: الـ Tester عنده **Username وPassword** بس، من غير معلومات تانية.
  - **Black box**: الـ Tester مش عارف أي حاجة غير الـ **Public IP**، زي المهاجم الخارجي.
- المحاضر قال: "الـ Vendor access بيتراجع كل **3 شهور**". ⚠ ده تكرار أعلى من المعيار.

### معناه بالظبط
- **White box testing**: اختبار بمعرفة كاملة.
- **Gray box testing**: اختبار بمعرفة جزئية.
- **Black box testing**: اختبار بدون معرفة (زي الهاكر الحقيقي).
- **Whitelist**: قايمة بالعناوين المسموح لها تدخل.
- ✅ **7.2.4** بيشمل كمان حسابات الـ Third-party/vendor.

---

## 7.7 — Application و Data Access (الوصول للداتا)

### المحاضر قال
- لازم أحدد **كل الـ repositories** اللي فيها داتا: Database، Excel، Application، File server.
- المحاضر قال: "لو فيه File فيه رقم كارت، لازم الـ Access عليه يبقى Restricted ومتوثق".
- المحاضر شرح **RBAC (Role-based access control)** في الـ Application: كل Role ليه Permissions محددة.
- المحاضر شرح **Database access**: بيتقيد بالـ Roles وبالـ Tables اللي الشخص محتاجها بس (Table-level).
- المحاضر قال: "الـ Query repositories (المكان اللي بيتعمل منه Query على الداتا) لازم يتقيد بالـ Application بدل الدخول المباشر".

### معناه بالظبط
- ✅ **7.2.6**: "All user access to query repositories of stored cardholder data is restricted as follows: via applications or other programmatic methods, with access and allowed actions based on user roles and least privileges, and only the responsible administrator(s) can directly access or query repositories of stored CHD."
- **Query repository**: قاعدة بيانات أو مكان بيتعمل فيه Query على الداتا.
- **Table-level access**: الصلاحية على جدول معين.
- **Programmatic access**: الوصول عن طريق Application وليس مباشرة.

---

## 7.8 — الـ Access Control Systems (نظم التحكم في الصلاحيات)

### المحاضر قال
- الـ **Access control system** بيتحكم في الصلاحيات بشكل مركزي. أمثلة:
  - **Active Directory (AD)**: مركزي للـ Users والـ Groups، وبيتعمله Policy (Password، Lockout).
  - **LDAP (Lightweight Directory Access Protocol)**: البروتوكول اللي AD بيتكلم بيه. المحاضر قال: "LDAP على port 389 غير مشفر، و**LDAPS** على port 636 مشفر".
  - **PAM (Privileged Access Management)**: بيدير حسابات الـ Admin ويسجل كل اللي بيعمله.
  - **RADIUS / TACACS+**: للـ Network devices.
  - **SSO (Single Sign-On)**: دخول واحد لكل الـ Applications.
- المحاضر قال: "الـ SSO بيتعامل معاه كـ Access control system لو بيغطي كل الـ System components".
- المحاضر قال: "الـ Access control system لازم يكون **Deny all by default**".

### معناه بالظبط
- ✅ **7.3.1**: "An access control system(s) is in place that restricts access based on a user's need to know and covers all system components."
- ✅ **7.3.2**: "The access control system(s) is configured to enforce permissions assigned to individuals, applications, and systems based on job classification and function."
- ✅ **7.3.3**: "The access control system(s) is set to 'deny all' by default."
- **LDAP / LDAPS**: ✅ LDAPS بيستخدم TLS.
- **PAM**: نظام بيخزن الباسوردات للـ Admin ويعمل Session recording.
- **SSO**: دخول واحد بيفتح كل الـ Applications، ولو اتسرق الـ SSO ممكن يبقى خطر كبير.

---

## 7.9 — Deny-all by default (الرفض الافتراضي)

### المحاضر قال
- القاعدة: **الكل ممنوع إلا اللي مذكور**.
- المحاضر شرح بالـ Firewall: "Deny all الأول، وبعدين نفتح اللي محتاجينه بس".
- المحاضر شرح **Group-based access**: كل Group ليه Policy (Database group، Network group، Application group، Infosec group، Management group). الـ User بيتضاف للـ Group المناسب.

### معناه بالظبط
- ✅ **7.3.3**: "The access control system(s) is set to 'deny all' by default."
- **Group**: مجموعة مستخدمين ليهم نفس الصلاحيات.

---

## 7.10 — Password Expiry (انتهاء الباسورد)  [من المحاضرة]

### المحاضر قال
- الباسورد بيتغير **كل 90 يوم**.
- لو الشخص ما دخلش **90 يوم**، الـ account بيتعمل له Disable.
- المحاضر قال: "ده بيتحكم فيه الـ Policy، والـ Requirement 8.3.9 بيطلبه".

### معناه بالظبط
- ✅ **8.3.9** (⚠ الرقم ده من Requirement 8، ومش متراجع في التسجيل): الباسورد لازم يتغير كل 90 يوم لو هو الـ factor الوحيد.
- **Disable**: الحساب بيتقفل ومايقدرش يدخل.

---

## 7.11 — ملخص الـ Requirement 7 (المراجعة)

| الموضوع | المطلوب | المعيار (✅) |
|---|---|---|
| Policy | مكتوبة ومحدثة | 7.1.1 |
| Access control model | معرّف ومناسب للـ Business | 7.2.1 |
| Assignment | على أساس الـ Job function | 7.2.2 |
| Approval | من مسؤول مخوّل | 7.2.3 |
| User access review | كل 6 شهور (المحاضر: كل 3) | 7.2.4 |
| Application/System accounts | موثقة ومُدارة | 7.2.5 |
| Query repositories | مقيّدة ومن خلال Application | 7.2.6 |
| Access control system | مركزي، Need-to-know، Deny all | 7.3.1 / 7.3.2 / 7.3.3 |
| Vendor access | محدود بوقت وبهدف | 7.2.4 (⚠) |

---

> **الخطوة الجاية:** Requirement 8 (الهوية والمصادقة: Unique IDs، Password، MFA).
