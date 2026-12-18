# R08 — Requirement 8: تحديد الهوية والمصادقة (Identification & Authentication)

> ⚠ = محتاج تأكيد أو التفريغ فيه غلط محتمل. ✅ = متراجع في PCI DSS v4.0.1 (8.2.2 Shared IDs، 8.3.1 User auth، 8.3.6 Password length، 8.4.2/8.4.3 MFA، 8.6.1 System accounts).
> المصادر: Authentication_UniqueID_AccountabilityForm_MFA_UserReview ✅، PasswordHistory_Documentation_Tokens_MFA_NonConsole ✅ (جزء)، Session_Idle_Factors_Lockout_PasswordLength (لسه — بيتكتب بعد القراءة)، Authentication_Audit_Services_Assessment_Checklist (لسه).

## 8.1 — Unique ID لكل شخص (8.2.2 و8.2.1)
- ✅ **8.2.2**: كل يوزر لازم يكون ليه **ID فريد (Unique)** على كل System Component. ممنوع Shared/Generic accounts إلا لو اتعمل له Exception.
- المحاضر شرح إزاي يتطبق:
  - اليوزر نيم بيكون **رقم وظيفي** أو اسم الموظف، عشان يبقى معروف.
  - ممنوع: `Admin`، `DBA`، `User1`، أي Generic أو Default.
  - ممنوع: **Shared Account**: يوزر واحد بيستخدمه أكتر من شخص (زي `dbadmin` لـ 5 أشخاص) — عشان لو حصل Action ماعرفش مين عمله.
- المحاضر قال: **Default Account** (زي Admin بتاع الراوتر/الفايروول) لازم يتغير اسمه.

## 8.2 — Accountability Form (نموذج المسؤولية)
- لو في Account Default أو Generic مش قادر أغيره أو أعمله Disable (لأن السيستم بيتوقف لو اتقفل):
  - بيتعمل **Accountability Form**: بيتكتب فيه اسم الـ Account، ومين المسؤول عنه، والـ Business Justification، ويتوقع عليه الـ Management.
  - ⚠ المحاضر قال: الـ Accountability Form ده Exception وده لازم يتراجع.
- المحاضر قال: للـ **Third-party / Vendor Accounts**: الـ Vendor Account لازم يبقى باسم الـ Vendor (External User) ويتعمله Form بيتحدد فيه المدة والـ Purpose.

## 8.3 — Creating / Changing Accounts (إجراءات إضافة الـ Users)
- ✅ أي يوزر جديد لازم:
  1. طلب رسمي (Request) من الـ Manager.
  2. موافقة (Approval) من الـ Authorized Personnel.
  3. الـ Identity Management Team بيعمله Create بعد الـ Approval.
  4. الـ Privileges تتعطى **حسب الـ Role** (من R07).
- ✅ **Privileged Accounts** (Admin) بيتعمل لها Approval منفصل ويتوثق.
- المحاضر قال: **الـ Accounts اللي بتتعمل بدون Approval = Finding**.

## 8.4 — User Access Review و Inactive Accounts
- ✅ **8.2.6**: الـ Accounts اللي مش بتتستخدم لأكتر من **90 يوم** لازم يتعمل لها **Disable** أو **Remove**.
- ✅ **User Access Review** (Privileged): لازم يتعمل **كل 6 شهور** حسب الـ PDF، والمحاضر بيعمله **كل 3 شهور** (كوارتر) عشان يغطي كذا Requirement مع بعض (Requirement 7.2.4 و8.2.6 و8.6.x).
- المحاضر قال: الـ Review بيتعمل من الـ Logs والـ Account List، ويتعمل Evidence.

## 8.5 — Password Policy (8.3.x)  [من PasswordHistory]
- ✅ **8.3.6**: الـ Password لازم يبقى **12 حرف على الأقل** (أو 8 لو الـ System مش بيدعم 12) وفيه **Letters + Numbers** (Complex).
  - المحاضر قال: "الـ Password بتتكون من حروف، أرقام، Symbols، ومش بتتكرر". ⚠ مع الـ Upper/Lower case.
- ✅ **8.3.7 (Password History)**: ممنوع إعادة استخدام آخر **4 Passwords**. المحاضر مثال: `Mohammed1234` لازم يتغير 5 مرات قبل ما يرجع.
- ✅ **8.3.9 (Password Expiry)**: لو الـ Password هو الـ Only Factor، لازم يتغير **كل 90 يوم**. ولو فيه MFA، الـ Expiry مش إلزامي (بس بيتعمل Risk-based).
- ✅ **8.3.4 (Lockout)**: بعد **10 محاولات فاشلة** يتقفل الـ Account (المحاضر قال 6 زمان وبقى 10؛ ⚠ الـ PDF بيقول 10 حالياً)، ويتفك بعد **30 دقيقة** أو بواسطة الـ Admin.
- ✅ **8.2.8 (Idle Timeout)**: الـ Session لو فضيت **15 دقيقة** لازم تتقفل (Re-login).
- ✅ **Password Documentation**: لازم يبقى Procedure مكتوب لإزاي تغير الـ Password، وإزاي تفك الـ Lockout، وإزاي تغير الـ Username.
- المحاضر قال: **Password Standard** (الـ Length، الـ Complexity، الـ History، الـ Expiry) لازم يتكتب ويتراجع.
- ✅ **Password Storage**: الـ Password ممنوع يتخزن في Clear Text، ولازم يتعمله Hash قوي (Salted/Strong) — ⚠ من المعرفة العامة.

## 8.6 — Authentication Factors و MFA (8.4.x)
- ✅ **8.4.1**: الـ MFA لازم يتطبق على **كل Non-console Access للـ CDE** (أي دخول عن طريق الشبكة).
- ✅ **8.4.2**: MFA لكل **Remote Access** من برا الـ Entity (VPN).
- المحاضر شرح الـ **Factors**:
  1. **Something you know** (الباسورد/PIN).
  2. **Something you have** (Token، Smart Card، Mobile OTP، Push Notification).
  3. **Something you are** (Biometric: بصمة، صوت، وجه).
- ✅ الـ **Two Factors** لازم يكونوا **مختلفين** (مش اتنين باسورد). Password + OTP ✅؛ Password + Password ❌.
- **أنواع الـ Tokens** (المحاضر ذكرها):
  - **Hard Token**: جهاز صغير بيطلع OTP (زي توكن HSBC)، ومش شائع.
  - **Soft Token**: تطبيق على الموبايل (Authenticator)، أو SMS OTP (⚠ SMS OTP ضعيف بس مقبول حسب الـ Risk).
  - **Smart Card**: كارت فيه chip بيتحط في الـ Reader.
  - **USB Token**: بيتحط في الكمبيوتر (⚠ المحاضر قال إن الـ USB ممنوع في سياق معين).
- المحاضر شرح **Push Notification / Security Boot Check**: المستخدم بياخد Notification على الموبايل وبيضغط Approve. ⚠ المحاضر قال إن ده مش مقبول كـ Factor لو ماتربطش بالجهاز.
- ✅ **8.4.3**: لو الـ Token مربوط بالجهاز (Device-bound) ممكن يتقبل؛ لو مش مربوط، لا.
- ✅ **8.4.2 (Non-console)**: المحاضر قال: **Console Access** (كابل Back-to-back) ما يحتاجش MFA، أما الـ Non-console (RDP / SSH من الشبكة) لازم MFA.
- المحاضر قال: **MFA System** (المسؤول عنه) بيكون الـ IT؛ لازم يتعمله Hardening (زي R02).
- ✅ **MFA Replay Attack**: الـ OTP لازم يكون One-time ومايتكررش.
- ⚠ المحاضر قال إن **MFA ممكن يتعمله Bypass** لو حد عمل Override للـ Admin؛ ده Finding.

## 8.7 — Service Accounts (Non-interactive)
- ✅ (من R02) الـ Service Account مايتعملهوش Interactive Login.
- ✅ **8.6.1–8.6.3**: الـ Service Account Password ممنوع يتكتب Hard-coded في الـ Code، وممنوع يتخزن في الـ Logs، ولازم يتغير دورياً.

## 8.8 — Documentation و Policy (8.1.x)
- ✅ Policy للـ Identification والـ Authentication، وProcedures مكتوبة ومحدثة.
- ✅ Roles & Responsibilities لكل Process (Create، Modify، Remove، Review).

## 8.9 — ملخص سريع
1. Unique ID لكل يوزر؛ ممنوع Shared/Generic.
2. Accountability Form للـ Exceptions.
3. Password: 12 حرف، Complex، History 4، Expiry 90 (لو Password only)، Lockout 10 محاولات.
4. Idle timeout 15 دقيقة.
5. MFA: على كل Non-console للـ CDE، وعلى كل Remote Access من برا.
6. Factors مختلفين (Know/Have/Are).
7. Inactive account > 90 يوم → Disable.

## 8.10 — تفاصيل من تسجيل Session_Idle_Factors_Lockout_PasswordLength  [PCI_Recording_Session_Idle_Factors_Lockout_PasswordLength]
- ✅ **8.2.8 (Session Idle)**: لو الـ Session قعدت **15 دقيقة** من غير Activity، لازم اليوزر يعمل Re-authenticate.
  - المحاضر وضح: الـ Activity = Mouse/Keyboard. لو الكيبورد أو الماوس اتحرك، الـ Session بتفضل Active.
  - ⚠ المحاضر سأل: "لو بعمل Download وأنا مش بحرك الماوس؟" — ده محتاج يتأكد من الـ Configuration.
- **Authentication Factors** (المحاضر شرحها بالتفصيل):
  - **Something you know**: الباسورد/PIN اللي اليوزر عارفه.
  - **Something you have**: الـ OTP أو التوكن أو الموبايل.
  - **Something you are**: البصمة، الوجه، الصوت (Biometric) — ⚠ المحاضر قال إن البايومتريك "ما بيتغيرش ويتعمله Strong Protection".
- ✅ **8.3.2 / 8.3.1 (Strong Cryptography للـ Authentication Factors)**: الـ Username والـ Password والـ OTP لازم **يتشفروا (Unreadable)** أثناء النقل (في الـ Network) وفي التخزين (في الـ Database). ممنوع أي Clear Text.
- ✅ **Re-verification قبل التعديل**: أي تعديل على الـ Authentication Factor (زي تغيير الباسورد أو الـ Token) لازم يتعمل بعد **Re-authentication** (المحاضر مثال: قبل ما تغير الباسورد تدخل الباسورد القديمة).
- ✅ **8.3.4 (Lockout)**: بعد **10 محاولات فاشلة** لازم الـ User يتقفل. ⚠ المحاضر قال: "لو لقيت الـ Lockout بعد 6 محاولات ده Compliant (أقل من 10)؛ لو 11 ده فيه Finding" — ⚠ الكلام عن 6 مش مطلوب، المعيار بيقول "مش أكتر من 10".
- ✅ **Lockout Duration**: الـ Account بيفضل مقفول **30 دقيقة** أو لحد ما الـ Admin يفكه.
- ✅ **8.3.6 (Password Length)**: لازم **12 حرف على الأقل** (أو 8 لو الـ System مش بيدعم 12 — ومحتاج Documentation بالـ Vendor Limitation).
  - المحاضر قال: الـ Password لازم تبقى **Complex**: Uppercase + Lowercase + Numbers + Special Characters.
  - ⚠ مثال المحاضر: `محمد@12334` — الـ Complexity موجود لكن محتاج يبقى 12 حرف (ده فيه 10 حروف تقريباً).
- المحاضر قال: "لو السيستم ما بيدعمش 12، ممكن 8 بعد Documentation" — ✅ ده متفق مع 8.3.6 (لحد ما يتحدث).

## 8.11 — Application Credentials و Debug Logs  [PCI_Recording_Logs_NoCredentials_8.6.3_TRA_Passwords_Physical_Scope]
- ✅ **8.6.2**: ممنوع إن الـ **Username أو Password أو أي Authentication Factor** يتكتب **Hard-coded** في الكود أو الـ Configuration files (Plain / Masked / Encrypted غير آمن).
- ✅ **8.6.3**: ممنوع إن الـ Passwords تتخزن في **Error Logs / Debug Logs / Exception Files**. المحاضر قال: "لو حد عمل Error، الـ Log بيسجل الـ Username والـ Password بالغلط؛ ده ممنوع."
- ✅ **8.3.9 / Application Password Rotation**: الـ Application Passwords لازم تتغير **Periodically** حسب الـ **Targeted Risk Analysis** (المحاضر قال: "it's your call" — تقدر تحدد 90 يوم أو أقل حسب الـ Risk).
- المحاضر قال: الـ Password Complexity لازم تتحدد حسب الـ TRA، لكن الـ Minimum 12 characters (8.3.6) بيفضل الأساس (المحاضر قال: "الـ 8 ممكن لو فيه Exception موثق").
- ✅ الـ **Exception** لازم يتوثق بالـ TRA، ويتعمل له Review.

## 8.12 — Physical Scope و Access Cards (من نفس التسجيل)
- المحاضر ربط الـ Physical Scope بالـ Data Center والـ Paper Storage والـ Archive. الـ Scope بيتحدد بالـ **Location** اللي فيها داتا كارت، مش بالـ Floor كله.
