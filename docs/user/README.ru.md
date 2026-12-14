[English](../../README.md) | [Português (Brasil)](README.pt-BR.md) | [Español](README.es.md) | [Català](README.ca.md) | [Italiano](README.it.md) | [简体中文](README.zh-CN.md) | **Русский** | [Bahasa Indonesia](README.id.md) | [Polski](README.pl.md) | [日本語](README.ja.md) | [العربية](README.ar.md) | [Ελληνικά](README.el.md) | [Türkçe](README.tr.md) | [עברית](README.he.md)

# О проекте

Автоматический перенос исполняемых файлов PlayStation 5 и PlayStation 4 в нативные бинарники Linux, Windows и macOS (плюс экспериментальная цель для iOS).

Ryty - это форк AnyPS5 - см. благодарности в основном README.

Включает [relinker](../../core/relinker), который преобразует исполняемый файл в нативный формат целевой системы, и реализации [системных prx-библиотек](../../core/libs/prx), подходящие для динамической линковки. Без эмуляции и отдельного процесса среды выполнения.

[Использование](USAGE.md), [Инструкции по сборке](../dev/BUILD.md), [Архитектура](../dev/ARCHITECTURE.md), [Технический долг проекта](../dev/TechnicalDebt.md), [соглашения о стиле кода](../dev/CONVENTIONS.md), [участие в разработке](../../CONTRIBUTING.md)

## Статус

[![libraries](https://aarvsn.github.io/Ryty/badge-libraries.svg)](https://aarvsn.github.io/Ryty/progress.html) [![RDNA2 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders.svg)](https://aarvsn.github.io/Ryty/progress.html) [![gfx1013 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders-gfx1013.svg)](https://aarvsn.github.io/Ryty/progress.html) [![implemented in 7 days](https://aarvsn.github.io/Ryty/badge-week.svg)](https://aarvsn.github.io/Ryty/history.html)

[![progress map](https://aarvsn.github.io/Ryty/progress.svg)](https://aarvsn.github.io/Ryty/progress.html)

[История прогресса](https://aarvsn.github.io/Ryty/history.html)

<sub>* Системные библиотеки: процент функций, известных проекту на данный момент (объявленных в [core/libs/prx](../../core/libs/prx)), а не всех системных функций PS5. Общее число растёт по мере объявления новых функций.</sub>

Неподдерживаемые или неожиданные состояния выбрасывают исключение C++, обычно `std::runtime_error`. Исключение, которое никто не перехватил, выводит свой `what()` в stderr и завершает процесс.

[Рекомпилятор шейдеров](../../core/shader/recompiler/Recompiler.cpp) успешно генерирует SPIR-V (проверяется через [Spirv-Tools](../../3rdparty/SPIRV-Tools) при сборке с `ANYPS5_ENABLE_SPIRV_TOOLS`).

## Совместимость

Статус по каждой игре и отчёты о тестировании находятся в обсуждениях GitHub, по одной ветке на игру. Смотрите [список совместимости игр](COMPATIBILITY.md) для протестированных игр и известных проблем.

## Назначение управления

Поддерживаются игровые контроллеры с раскладкой SDL, включая аналоговые стики и триггеры. Управление с клавиатуры и мыши настраивается файлом `ryty-input.ini`. Поддерживаемые устройства и формат конфигурации описаны в разделе [назначение управления](INPUT_MAPPING.md).

## Отказ от ответственности

Проект предназначен для целей совместимости, взаимодействия, исследований и сохранения. Он не содержит, не распространяет и не требует программного обеспечения, защищённого авторским правом, прошивок, криптографических ключей или проприетарных библиотек. Пользователи несут ответственность за то, чтобы любые бинарные файлы, используемые с этим проектом, были получены и использовались в соответствии с применимым законодательством и условиями соответствующих лицензий.

Ryty — независимый проект, не связанный с Sony Interactive Entertainment, не уполномоченный и не одобренный ею. «PlayStation» и «PS5» являются товарными знаками Sony Interactive Entertainment Inc.

## Лицензия

Проект распространяется по лицензии GNU General Public License только версии 2.
