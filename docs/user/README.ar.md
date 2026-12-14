[English](../../README.md) | [Português (Brasil)](README.pt-BR.md) | [Español](README.es.md) | [Català](README.ca.md) | [Italiano](README.it.md) | [简体中文](README.zh-CN.md) | [Русский](README.ru.md) | [Bahasa Indonesia](README.id.md) | [Polski](README.pl.md) | [日本語](README.ja.md) | **العربية** | [Ελληνικά](README.el.md) | [Türkçe](README.tr.md) | [עברית](README.he.md)

# نبذة

نقل تلقائي لملفات PlayStation 5 و PlayStation 4 التنفيذية إلى ملفات ثنائية أصلية لنظامي Linux و Windows و macOS (مع هدف تجريبي لنظام iOS).

Ryty هو تفرع (fork) من AnyPS5 - انظر الإشادات في ملف README الرئيسي.

يتضمن [relinker](../../core/relinker) يحوّل الملف التنفيذي إلى الصيغة الأصلية للنظام الهدف، وتطبيقات لمكتبات [system prx](../../core/libs/prx) المناسبة للربط الديناميكي. لا محاكاة ولا عملية runtime منفصلة.

، [الاستخدام](USAGE.md)، [تعليمات البناء](../dev/BUILD.md)، [البنية](../dev/ARCHITECTURE.md)، [الدين التقني للمشروع](../dev/TechnicalDebt.md)، [اصطلاحات نمط الكود](../dev/CONVENTIONS.md)، [المساهمة](../../CONTRIBUTING.md)

## الحالة

[![libraries](https://aarvsn.github.io/Ryty/badge-libraries.svg)](https://aarvsn.github.io/Ryty/progress.html) [![RDNA2 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders.svg)](https://aarvsn.github.io/Ryty/progress.html) [![gfx1013 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders-gfx1013.svg)](https://aarvsn.github.io/Ryty/progress.html) [![implemented in 7 days](https://aarvsn.github.io/Ryty/badge-week.svg)](https://aarvsn.github.io/Ryty/history.html)

[![progress map](https://aarvsn.github.io/Ryty/progress.svg)](https://aarvsn.github.io/Ryty/progress.html)

[سجل التقدّم](https://aarvsn.github.io/Ryty/history.html)

<sub>* مكتبات النظام: نسبة الدوال المعروفة للمشروع حتى الآن (المعلنة في [core/libs/prx](../../core/libs/prx))، لا نسبة كل دوال نظام PS5. يزداد الإجمالي كلما أُعلن عن المزيد من الدوال.</sub>

الحالات غير المدعومة أو غير المتوقعة تُطلق استثناءً في C++، عادةً `std::runtime_error`. والاستثناء الذي لا يلتقطه أحد يطبع `what()` الخاص به إلى stderr وينهي العملية.

[مُعيد تجميع الشيدر](../../core/shader/recompiler/Recompiler.cpp) ينتج SPIR-V بنجاح (يُتحقق منه عبر [Spirv-Tools](../../3rdparty/SPIRV-Tools) عند البناء مع `ANYPS5_ENABLE_SPIRV_TOOLS`).

## التوافق

تتوفر حالة كل لعبة وتقارير الاختبار في مناقشات GitHub، بسلسلة واحدة لكل عنوان. راجع [قائمة توافق الألعاب](COMPATIBILITY.md) لمعرفة الألعاب المختبرة والمشكلات المعروفة.

## تعيين الإدخال

تُدعم أذرع التحكم المعيّنة عبر SDL، بما في ذلك العصي التناظرية والزنادات. يمكن تهيئة التحكم بلوحة المفاتيح والفأرة عبر ملف `ryty-input.ini`. راجع [تعيين الإدخال](INPUT_MAPPING.md) لمعرفة الأجهزة المدعومة وصيغة التهيئة.

## إخلاء المسؤولية

هذا المشروع مخصص لأغراض التشغيل البيني والبحث والحفظ والتوافق. لا يتضمن برمجيات أو firmware أو مفاتيح تشفير أو مكتبات احتكارية محمية بحقوق النشر، ولا يوزّعها أو يتطلبها. المستخدمون مسؤولون عن ضمان أن أي ملفات ثنائية تُستخدم مع هذا المشروع قد حُصل عليها واستُخدمت وفقًا للقوانين السارية وشروط تراخيصها.

Ryty مشروع مستقل، وغير تابع لـ Sony Interactive Entertainment ولا مصرّح به أو معتمد منها. "PlayStation" و"PS5" علامتان تجاريتان لشركة Sony Interactive Entertainment Inc.

## الترخيص

هذا المشروع مرخّص بموجب GNU General Public License الإصدار 2 فقط.
