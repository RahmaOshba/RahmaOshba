# R09 — Requirement 9: التحكم في الوصول الفيزيائي (Physical Security)

> ⚠ = محتاج تأكيد أو التفريغ فيه غلط محتمل. ✅ = متراجع في PCI DSS v4.0.1 (9.4.1 Media، 9.5.1 POI، 9.5.1.1 POI list، 9.5.1.2 POI inspection، 9.5.1.3 POI training).
> المصادر: POI_Training_DeviceList_Inspection_Wireless ✅، Archive_Room_Cabinets_CCTV_Visitors_Retention ✅ (جزء)، Media_Backup_Classification_Courier_POI_Tampering ✅ (جزء).
> ⚠ تسجيل Archive_Room فيه كلام كتير خارج الموضوع (نقاش جانبي بين الحضور) اتشال ومتكتبش؛ اللي فوق هو المادة فقط.

## 9.1 — الفكرة العامة
- المحاضر قال: الـ Physical Security مش بتعتمد على الـ Fire Alarm أو الـ Power؛ دي Business Continuity (BCM). الـ PCI بيركز على **الوصول (Access)** بس.
- ✅ الـ Requirement بيتكلم عن: **حماية الأماكن الحساسة**، **التحكم في الدخول والخروج**، **تسجيل الزوار**، و**حماية الـ Media والـ POI**.

## 9.2 — Sensitive Areas (الأماكن الحساسة)
- ✅ **9.2.x / 9.3.x**: أي مكان فيه Card Data (Archive Room، Data Center، Card Production Room، Cabinets) = **Sensitive Area**.
- المحاضر شرح مثال: Archive Room فيها دولاب فيه كود (CDE)، ودولاب فيه ورق (ممكن يكون CDE)، ودولاب فيه ألعاب أطفال (Out-of-Scope).
- الحل: **Access Control** على الباب كله (مش على الدولاب بس)، وكاميرا CCTV على الغرفة بالكامل بدون **Blind Spots**.
- ✅ الـ **Access Control** ممكن يكون: **Badge / Key Card / PIN / Biometric** (المحاضر قال: "مش بس مفتاح، ممكن يبقى كارت أو باسورد أو بصمة").
- ✅ الـ **Cabinets** اللي فيها داتا لازم تبقى **Locked** (مقفولة) على طول.

## 9.3 — Access Authorization و Review (9.3.x)
- ✅ الوصول للأماكن الحساسة لازم يتعمله **Authorization** (Need-to-know)، ويتراجع دورياً.
- ✅ الـ Visitor Log: كل زائر لازم يتسجل: الاسم، الشركة، الغرض، المقابل، الساعة، وبياخد **Visitor Badge** مختلف عن بادج الموظف.
- المحاضر قال: الزوار لازم يتعملهم **Escort** (مرافقة) طول ما هم جوه، وده اسمه **Secured First-Time (Escorted at all times)**.
- المحاضر قال: الـ Badge للزائر لازم يبقى **مختلف في اللون أو الشكل** عن بادج الموظف عشان يتميز.

## 9.4 — Media Storage و Retention (9.4.x)  [من Media_Backup]
- ✅ **9.4.1**: كل الـ Media اللي فيها Cardholder Data لازم تتحمي فيزيائياً (Physically Secured).
  - ✅ مثال: الكروت الملغية (المسحوبة من ATM) ممكن تفضل جوه صندوق مقفول، مش ممكن ترمى.
- ✅ **9.4.1.1**: الـ Offline Media Backup اللي فيه Cardholder Data لازم يتخزن في مكان **آمن** ويتراجع أمانه **كل 12 شهر**.
  - المحاضر قال: الـ Backup Tapes بتتشال سنة كاملة (مش 3 شهور)، وبعدها بتتعمل لها Destruction لو مش محتاجينها.
- ✅ **9.4.2**: كل الـ Media لازم يتصنف (**Classified**) حسب الحساسية (Confidential / Internal / Public).
- ✅ **9.4.3**: الـ Media اللي بتتبعت برا المكان (Courier) لازم يتعمله:
  - **Logging** (تسجيل محتوى الـ Media وطريقة النقل).
  - **Approval من الـ Management** قبل ما تطلع.
  - **Secure Courier** (شركة نقل معتمدة وموثقة) ⚠ المحاضر ذكر إن ده بيتعمل بـ "Certified Courier Company".
- ✅ **9.4.4**: الـ Inventory للـ Electronic Media (Disks, Tapes, USB) لازم يتعمل ويتحدث **كل 12 شهر**.
- ✅ **9.4.5**: الـ Destruction (إتلاف) للـ Hard Copy:
  - **Cross-cut Shredding** (تقطيع متقاطع).
  - **Incineration** (حرق).
  - **Pulping** (تفتيت لمسحوق).
  - المحاضر قال: الـ Container اللي فيها الداتا قبل الإتلاف لازم تبقى **Secure**.
- ✅ **9.4.5 (Electronic)**: الـ Electronic Media اللي مش محتاجها تتمسح بطريقة **Secure Delete / Wipe / Degauss / Physical Destruction** بحيث الداتا مايتسترجعش.

## 9.5 — POI Devices (أجهزة نقاط البيع والصرافات)  [من POI_Training + Media_Backup]
- ✅ **9.5.1**: الـ POI Devices اللي بتقرأ الكارت لازم تتحمي من التلاعب والاستبدال.
  - المحاضر شرح **Tampering**: تركيب Skimmer، أو Card Reader مزيف، أو Camera فوق الـ PIN Pad.
  - ✅ الـ **Wireless Tampering**: Access Point مزيف (Rogue AP) ⚠ المحاضر قال إن ده ممكن يبقى تحت التلاعب.
- ✅ **9.5.1.1**: **List محدثة** للـ POI Devices فيها:
  - Vendor & Model (زي CR600، CR800، CR83H ⚠ المحاضر ذكر إن دي موديلات من شركة معينة).
  - Location (مكان الجهاز بالظبط: التاجر، الفرع، الشارع).
  - Serial Number أو Asset ID.
  - Device Type.
  - Ownership (مين المسؤول: Terminal Team، Acquiring Team، Outsourced Cash Handling).
- ✅ **9.5.1.2**: الـ POI لازم يتفحص **دورياً** (Periodic Inspection) للكشف عن التلاعب أو الاستبدال.
  - ⚠ تكرار الفحص ونوعه بيتحدد في **Targeted Risk Analysis** للـ Entity (المحاضر قال كده).
  - الفحص بيتعمل على السطح (Surface) للجهاز: أي Sticker أو Skimmer أو تغيير في الـ Serial.
  - التوثيق بيتم بـ Screenshot مع التاريخ (المحاضر قال كده).
- ✅ **9.5.1.3**: التدريب (Training):
  - **General Awareness**: إن في تلاعب وإنهم يبلغوا.
  - **Specific Know-how**: إزاي يتصرفوا لو حصل تلاعب.
  - المحاضر قال: التدريب لازم يخلي الناس تعرف **السلوك المشبوه** (Suspicious Behavior) وتبلغ.
- ✅ **Rogue AP Scan**: لازم يتعمل **Wireless Scan** عشان يكشف أي Access Point مش مصرح (مرتبط بـ 11.2.1).
- المحاضر قال: المسؤولين عن الـ POI ممكن يكونوا: **Terminal Team**، **Acquiring Team** (من البنك)، أو **Outsourced Cash Handling** (شركة نقل الأموال). ⚠ ده وصف المحاضر.

## 9.6 — الـ CCTV (المراقبة بالكاميرات)  [من Archive_Room]
- ✅ الـ CCTV لازم يغطي كل نقطة دخول وخروج للأماكن الحساسة، ومايكونش فيه Blind Spots.
- ✅ الـ Recordings لازم تتحفظ **3 شهور** على الأقل (⚠ مش متأكد من الرقم في المعيار — محتاج تأكيد 9.4.x).
- المحاضر قال: الكاميرا **ما تكابتشرش رقم الكارت** (ممكن تصور الشاشة). ده مرتبط بـ "الكاميرا مش بتجيب الداتا".

## 9.7 — Restriction الدخول وتسجيل الحركة
- ✅ الـ Visitor Log يتراجع.
- ✅ الـ Access Log للـ Sensitive Area يتراجع دورياً.
- ✅ الـ **Physical Access Logs** بتتحفظ 3 شهور على الأقل (⚠).

## 9.8 — مراجعة سريعة
1. Access Control + CCTV على الأماكن الحساسة، بدون Blind spots.
2. Visitor Log + Escort + Badge مختلف.
3. Media: مؤمّن، متصنف، متسجل، Inventory كل 12 شهر.
4. Destruction: Cross-cut / Incineration / Pulping للـ Paper؛ Secure wipe للـ Electronic.
5. POI: List + Inspection + Training + Wireless scan.
