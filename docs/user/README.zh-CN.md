[English](../../README.md) | [Português (Brasil)](README.pt-BR.md) | [Español](README.es.md) | [Català](README.ca.md) | [Italiano](README.it.md) | **简体中文** | [Русский](README.ru.md) | [Bahasa Indonesia](README.id.md) | [Polski](README.pl.md) | [日本語](README.ja.md) | [العربية](README.ar.md) | [Ελληνικά](README.el.md) | [Türkçe](README.tr.md) | [עברית](README.he.md)

# 简介

将 PlayStation 5 和 PlayStation 4 可执行文件自动移植为原生 Linux、Windows 和 macOS 二进制文件（另含实验性 iOS 目标）。

Ryty 是 AnyPS5 的一个分支——参见主 README 中的致谢。

包含一个 [relinker](../../core/relinker)，可将可执行文件转换为目标系统的原生格式，以及适用于动态链接的[系统 prx 库](../../core/libs/prx)实现。无需模拟，也没有独立的运行时进程。

、[使用说明](USAGE.md)、[构建说明](../dev/BUILD.md)、[架构](../dev/ARCHITECTURE.md)、[项目技术债务](../dev/TechnicalDebt.md)、[代码风格约定](../dev/CONVENTIONS.md)、[贡献指南](../../CONTRIBUTING.md)

## 状态

[![libraries](https://aarvsn.github.io/Ryty/badge-libraries.svg)](https://aarvsn.github.io/Ryty/progress.html) [![RDNA2 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders.svg)](https://aarvsn.github.io/Ryty/progress.html) [![gfx1013 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders-gfx1013.svg)](https://aarvsn.github.io/Ryty/progress.html) [![implemented in 7 days](https://aarvsn.github.io/Ryty/badge-week.svg)](https://aarvsn.github.io/Ryty/history.html)

[![progress map](https://aarvsn.github.io/Ryty/progress.svg)](https://aarvsn.github.io/Ryty/progress.html)

[进度历史](https://aarvsn.github.io/Ryty/history.html)

<sub>* 系统库：项目目前已知函数（在 [core/libs/prx](../../core/libs/prx) 中声明）的百分比，而非 PS5 全部系统函数的百分比。随着声明的函数增多，总数会增长。</sub>

不支持或意外的状态会抛出 C++ 异常，通常是 `std::runtime_error`。没有被捕获的异常会把其 `what()` 输出到 stderr，然后进程终止。

[着色器重编译器](../../core/shader/recompiler/Recompiler.cpp)可成功生成 SPIR-V（使用 `ANYPS5_ENABLE_SPIRV_TOOLS` 构建时通过 [Spirv-Tools](../../3rdparty/SPIRV-Tools) 验证）。

## 兼容性

各游戏的状态与测试报告位于 GitHub 讨论区，每个游戏一个主题。已测试游戏和已知问题请参见[游戏兼容性列表](COMPATIBILITY.md)。

## 输入映射

支持 SDL 映射的游戏手柄，包括摇杆和扳机。键盘和鼠标操作可通过 `ryty-input.ini` 文件配置。支持的设备和配置格式请参阅[输入映射](INPUT_MAPPING.md)。

## 免责声明

本项目旨在用于互操作性、研究、保存和兼容性目的。本项目不包含、不分发也不需要任何受版权保护的软件、固件、加密密钥或专有库。用户有责任确保与本项目一起使用的任何二进制文件均按照适用法律及其各自的许可条款获取和使用。

Ryty 是一个独立项目，与 Sony Interactive Entertainment 没有关联，也未获得其授权或认可。“PlayStation”和“PS5”是 Sony Interactive Entertainment Inc. 的商标。

## 许可证

本项目仅依据 GNU General Public License 第 2 版授权。
