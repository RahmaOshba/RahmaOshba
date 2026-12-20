# مرجع المعيار: PCI Card Production and Provisioning – Physical Security Requirements and Test Procedures v3.0.1 (يونيو 2022)

**المصدر:** `77b436a0-PCI_CP_Physical_SR_TPs_v3.0.1_5.pdf`.
**الأرقام بين الأقواس:** رقم الصفحة في المعيار نفسه (ص 1 هو أول صفحة بعد الـ Overview).

---

## 1. المنطقة الخارجية (2.1-2.2)
- ✅ كل نقاط الدخول من السقف لازم تكون مقفولة من جوه، ولها magnetic contacts مراقبة (ص 22).
- ✅ الكاميرات الخارجية لازم تغطي كل الداخلين والخارجين بصورة واضحة، وتتراقب من الـ SCR أثناء ساعات العمل (ص 22).
- ✅ **الـ emergency exit:** له local audible alarm، ومراقب 24 ساعة، وعليه لافتة "emergency exit door with alarm" (ص 35).
- ✅ **الأبواب** مش بتفتح على الخارج مباشرة إلا لو emergency exits بإنذار (ص 35).
- ✅ **الشبابيك:** مش بتتفتح. لو بتتفتح لازم contact monitors (ص 35).

## 2. الـ Reception (2.3.1، ص 23-24)
- ✅ الـ mantrap لازم يكون الـ reception جواه، والتحكم فيه interlock، وكل الحركة مراقبة.
- ✅ الـ receptionist لازم يكون عنده view غير معطل على منطقة الاستقبال.
- ✅ الزوار بيتشافوا ويتاخد لهم **ID badge** قبل ما يدخلوا.
- ✅ الـ vendor لازم يكون عنده **قائمة** بالناس اللي مسموح لهم يجيبوا زوار.
- ✅ لو الـ receptionist بيتحكم في الأبواب الخارجية: الحيطة بتتعمل reinforced، وفيها **security window** (bullet-resistant، وفيه slot).
- ✅ لازم **تليفون** و**duress button** بيضرب alarm صامت لجهة مراقبة خارجية أو قسم شرطة.
- ✅ الـ card production staff يدخلوا من الـ main entrance أو من باب خاص بالموظفين، والباب ده **مايوديش مباشرة** للـ HSA.

## 3. الـ SCR (2.3.2، ص 25-27)
- ✅ **موقعه:** برّه الـ HSA، وفيه segregation بين الحراس والـ HSA staff.
- ✅ **مبنى:** concrete block أو ما يعادله، وفيه internal motion detector.
- ✅ **الباب:** in/out card reader مع anti-passback، والـ logs بتتسجل.
- ✅ **Software counter:** بيسجل الدخول والخروج.
- ✅ **Alarm 1:** لو فيه حركة والـ counter = 0 → alarm (ص 26).
- ✅ **Alarm 2 ⚠ (تصحيح):** لو مفيش حركة لمدة **15 دقيقة** والـ counter ≥ 1 → alarm (ص 26).
- ✅ الـ alarm لازم يكون صوت محلي، وكمان يتبعت للـ SCR وللشركة الخارجية أو الشرطة (ص 26).
- ✅ **الباب:** automatic closing، ولو اتفتح أكتر من 30 ثانية → صوت alarm (ص 26).
- ✅ **Person-by-person:** مثلاً mantrap أو turnstile، مع منع دخول اتنين مع بعض (ص 26).
- ✅ **Badging in/out:** لازم كل شخص يعمل full cycle (ص 26).
- ✅ **اتنين وسيلتين اتصال مستقلين** في الـ SCR (ص 26).
- ✅ **شاشة الـ access-control** لازم تعرض الحركات real-time، والحراس يقدروا يقارنوها بالـ CCTV (ص 27).
- ✅ **Security window** (bullet-resistant) للـ exchange بين الحراس والزوار (ص 27).
- ✅ **الشبابيك الخارجية:** bullet-resistant مع mirror film (ص 27).
- ✅ **الشبابيك الداخلية:** iron bars أو burglar-resistant glass أو glass-break detectors أو motion detectors (ص 28).
- ✅ **الشبابيك في الـ SCR:** مش بتتفتح (ص 28).
- ✅ **الـ CCTV والـ access-control servers:** في الـ SCR أو غرفة بنفس الأمان، **ومش جوه الـ HSA** (ص 28).
- ✅ **لو الـ reception بيتعمل فيه control:** نفس شروط الـ reception (ص 28).

## 4. الـ HSA (2.3.3-2.3.4، ص 29-33)
- ✅ **الأنشطة اللي لازم تكون جوه الـ HSA بس:** card manufacturing، chip embedding، personalization، storage، packaging، mailing، shipping/delivery، fulfillment، HCE/SE mobile provisioning (ص 29).
- ✅ **الـ staff:** ممنوع يدخلوا غير الحاجات المتعلقة بالإنتاج (ص 29).
- ✅ **لو فيه أكتر من نشاط:** لازم كل نشاط في منطقة منفصلة جوه الـ HSA (ص 29).
- ✅ **لو فيه أكتر من HSA في نفس المبنى:** لازم يكونوا متجاورين، عدا الـ mobile provisioning (ص 30).
- ✅ **ممنوع:** الأجهزة الإلكترونية (موبايل، كاميرات، PDA)، والأشياء الشخصية، والأكل والمشروبات. الأدوية والأنسجة الطبية مسموحة في شفاف (ص 33).
- ✅ **الـ goods/tools trap:** للإدخال والإخراج، والمياه والنفايات بتتعمل فيه (ص 33).
- ✅ **الـ access لازم يكون person-by-person:** عن طريق air lock أو single sluice أو security turnstile (ص 33).
- ✅ **الـ access control لازم يكون متوصل بالكمبيوتر اللي بيسجل كل الحركة** (ص 31).
- ✅ **Dual presence:** لو عدد الـ card production staff جوه أقل من 2 لأكتر من دقيقة → alarm (ص 31).
- ✅ **Alarm لما آخر واحد يخرج من الـ HSA** (ص 32).
- ✅ **Motion detectors:** في الـ HSA وكل الغرف، حتى لو مفيش إنتاج (ص 32).
- ✅ **Alarm لما الـ motion يتحس والـ counter = 0:** محلي وفي الـ SCR (ص 32).
- ✅ **الـ access-control server:** مش جوه الـ HSA، ولازم يكون في نفس المبنى (ص 33).

## 5. الـ Rooms جوه الـ HSA (2.3.5، ص 36-40)
- ✅ **الغرف المنفصلة جوه الـ HSA:** لازم تحقق كل متطلبات الـ HSA، ما عدا الـ person-by-person (ص 36).
- ✅ **Toilets:** ممنوعة إلا لو القانون المحلي بيطلبها، ولو موجودة مدخلها مراقب بالكاميرا (ص 36).
- ✅ **Fire doors:** لو موجودة ولازم تقفل، بتخضع لنفس الـ access controls (ص 36).
- ✅ **Pre-press:** لازم في غرفة منفصلة جوه الـ HSA (ص 36).
- ✅ **WIP ⚠ (تصحيح):** segregated من الإنتاج، وwire mesh، والباب بـ alarm بعد **60 ثانية** (مش 30) (ص 37).
- ✅ **WIP:** الـ CCTV لازم يغطي الغرفة كلها من غير blind spots (ص 37).
- ✅ **Destruction:** لازم غرفة منفصلة مخصصة للإتلاف جوه الـ HSA. ومن الـ third party ممكن يحصل في الـ loading bay بشروط مؤقتة (ص 37).
- ✅ **PIN mailer production:** لازم غرفة منفصلة جوه الـ HSA (ص 38).
- ✅ **الشخص اللي بيطبع الـ PIN:** ماينفعش يشارك في بيرسوناليزيشن الكروت المرتبطة بيه (ص 38).
- ✅ **PIN mailers:** متطبوعة بحيث ماينفعش الـ PIN يتشاف غير لما الظرف يتفتح، ومقفول بشكل tamper-evident (ص 38).
- ✅ **Server room و key management:** غرفة منفصلة جوه الـ personalization HSA، وCCTV داخلي (ص 39-40).
- ✅ **الكاميرات في server room:** مفيش zoom، ومش بتشوف الـ keystrokes (ص 40).
- ✅ **Vault:** المكان الأساسي للأمان. بيتخزن فيه: الكروت المستنية بيرسوناليزيشن، والـ security components، والمواد المستنية الإتلاف، والـ samples، والكروت المعمولة بالداتا لحد الشحن (ص 40).

## 6. الـ Internal Security (2.4، ص 48-63)
- ✅ **Alarm لما باب أو gate لمنطقة مقيدة يتسيب مفتوح أكتر من 30 ثانية:** local alarms أو flashing lights (ص 48).
- ✅ **الـ alarm system لازم يكون عليه backup power لـ 48 ساعة** (ص 48).
- ✅ **الـ vendor لازم يتبلغ في real time** لو الـ backup اتشغل (ص 48).
- ✅ **الـ alarm activation/deactivation** لازم يتراجع من جهاز إلكتروني أو حراس (ص 48).
- ✅ **Alarm codes:** معروفة للحراس بس، وبتتلغي لما حد يخرج (ص 49).
- ✅ **Access contacts و motion detectors:** لازم تتفعل في الأماكن اللي مفيش فيها ناس (vault، storage، production، S&D) (ص 49).
- ✅ **ID badges:** كل فرد عنده photo ID، والـ temporary badge مش لازم فيه صورة (ص 50).
- ✅ **ID badge ماينفعش يكون فيه اسم الشركة أو أي معلومة تعرف الـ vendor** (ص 50).
- ✅ **الـ access لازم يكون بس في أوقات العمل وبس للأماكن اللي الوظيفة محتاجاها** (ص 50).
- ✅ **الـ badge اللي بيتفقد لازم يتبلغ للـ physical security manager فوراً** (ص 51).
- ✅ **الـ access card inventory:** الـ physical security manager مسؤول عنه، dual control للتوزيع، والـ badges بتتشال قبل ما الموظف يمشي (ص 51).
- ✅ **Backup power للـ access-control لـ 48 ساعة، وcontingency plans لو الـ outage أكتر من 48 ساعة** (ص 52).
- ✅ **Duress buttons:** في الـ reception، والـ SCR، والـ vault، والـ S&D، وكل مدخل للـ card production staff (ص 56).
- ✅ **Duress response:** خلال دقيقتين (event verification)، واختبار كل ربع سنة (ص 56-57).
- ✅ **Keys:** dual control، وkey logbook مرقم، والـ master keys بس للـ physical security manager والـ executive managers، والمراجعة ربع سنوية (ص 57-59).
- ✅ **Safe/vault combinations:** لازم تتغير لما حد يتشال من القائمة (ص 59).
- ✅ **CCTV:** اختبار كل شهر، وطول الـ logs سنتين، وdisconnect = video loss alarm بصوت (ص 60).
- ✅ **الـ clocks:** متزامنة مع الـ real time في حدود ثانيتين (ص 60).
- ✅ **الـ server rooms و PIN-mailer rooms:** مفيش zoom أو scanning في الكاميرات (ص 60).

## 7. الـ S&D والـ CCTV (2.3.4.x، ص 47)
- ✅ **كاميرا خارجية واحدة** بتغطي باب الـ S&D وبيئته.
- ✅ **كاميرتين** في الـ outer room بيغطوا كل جوانب العربية.
- ✅ **كاميرا واحدة** في الـ inner room بتغطي العمليات.
- ✅ الصور لازم تظهر real-time على الـ SCR، وعلى monitor جنب الـ security window (ص 47).

---

## 8. تصحيحات على الملف (ملخص)
1. **الـ SCR:** "لا حركة 15 دقيقة" (مش 60 ثانية).
2. **الـ S&D CCTV:** 1 خارجي + 2 في الـ outer + 1 في الـ inner.
3. **الـ WIP:** الباب alarm بعد 60 ثانية (مش 30).
4. **الـ PIN printing:** غرفة منفصلة جوه الـ HSA، والشخص اللي بيطبع الـ PIN ماينفعش يعمل بيرسوناليزيشن لنفس الكروت.
5. **المصنع بيعمل نشاطين:** المعيار بيقول مناطق منفصلة جوه الـ HSA، مش HSM مختلف بالضرورة.
6. **الـ SCR:** لازم يكون فيه alarm فقدان الـ CCTV، وalarm الـ backup power.
7. **الـ reception:** لازم تليفون، وduress button، وsecurity window لو الـ receptionist بيتحكم في الأبواب الخارجية.
8. **الـ windows في الـ SCR:** glass-break detector مش tamper.

---

## 9. ⚠ نقاط المعيار اللي محتاجة مراجعة قبل الامتحان
- الـ "guard" في الـ SCR: المعيار بيقول staff مدرّب، بس مش بيحدد الأسماء بالظبط.
- الـ "reinforced" للحيطان: المعيار مش بيحدد السُمك بالسنتيمتر، بيقول "concrete block أو ما يعادله".
- الـ "2 كيلو" في الـ vault: مش مذكورة في المعيار.
- **الـ Vault door alarms:** المعيار مش بيوضح لو فيه alarm لازم، محتاج مراجعة قسم 3.7.2 (ص 75).
