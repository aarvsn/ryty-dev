[English](../../README.md) | [Português (Brasil)](README.pt-BR.md) | [Español](README.es.md) | [Català](README.ca.md) | [Italiano](README.it.md) | [简体中文](README.zh-CN.md) | [Русский](README.ru.md) | [Bahasa Indonesia](README.id.md) | [Polski](README.pl.md) | **日本語** | [العربية](README.ar.md) | [Ελληνικά](README.el.md) | [Türkçe](README.tr.md) | [עברית](README.he.md)

# 概要

PlayStation 5 および PlayStation 4 の実行ファイルを Linux・Windows・macOS のネイティブバイナリへ自動移植します（実験的な iOS ターゲットも含む）。

Ryty は AnyPS5 のフォークです。詳細はメイン README の謝辞を参照してください。

実行ファイルを対象システムのネイティブな形式に変換する [relinker](../../core/relinker) と、動的リンクに適した[システムの prx ライブラリ](../../core/libs/prx)の実装が含まれています。エミュレーションや、別の runtime のプロセスはありません。

、[使い方](USAGE.md)、[ビルド手順](../dev/BUILD.md)、[アーキテクチャ](../dev/ARCHITECTURE.md)、[プロジェクトの技術的負債](../dev/TechnicalDebt.md)、[コードスタイルの規約](../dev/CONVENTIONS.md)、[コントリビュートの方法](../../CONTRIBUTING.md)

## 状況

[![libraries](https://aarvsn.github.io/Ryty/badge-libraries.svg)](https://aarvsn.github.io/Ryty/progress.html) [![RDNA2 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders.svg)](https://aarvsn.github.io/Ryty/progress.html) [![gfx1013 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders-gfx1013.svg)](https://aarvsn.github.io/Ryty/progress.html) [![implemented in 7 days](https://aarvsn.github.io/Ryty/badge-week.svg)](https://aarvsn.github.io/Ryty/history.html)

[![progress map](https://aarvsn.github.io/Ryty/progress.svg)](https://aarvsn.github.io/Ryty/progress.html)

[進捗の履歴](https://aarvsn.github.io/Ryty/history.html)

<sub>* システムライブラリ：これまでにプロジェクトが把握している関数（[core/libs/prx](../../core/libs/prx) で宣言されているもの）に対する割合であり、PS5 のすべてのシステム関数に対する割合ではありません。宣言される関数が増えるにつれて、総数も増えていきます。</sub>

サポートされていない状態や予期しない状態では、C++ の例外（通常は `std::runtime_error`）が投げられます。どこにも捕捉されない例外は、その `what()` を stderr に出力して、プロセスを終了します。

[シェーダーの再コンパイラー](../../core/shader/recompiler/Recompiler.cpp)は、SPIR-V を正しく生成します（`ANYPS5_ENABLE_SPIRV_TOOLS` を指定してビルドした場合は、[Spirv-Tools](../../3rdparty/SPIRV-Tools) で検証されます）。

## 互換性

ゲームごとのステータスとテストレポートは GitHub のディスカッションに、タイトルごとに 1 スレッドであります。テスト済みゲームと既知の問題は[ゲーム互換性リスト](COMPATIBILITY.md)を参照してください。

## 入力のマッピング

アナログスティックとトリガーを含め、SDL でマッピングされたゲームコントローラーに対応しています。キーボードとマウスの操作は、`ryty-input.ini` ファイルで設定できます。対応しているデバイスと設定の形式については、[入力のマッピング](INPUT_MAPPING.md)をご覧ください。

## 免責事項

このプロジェクトは、相互運用性、研究、保存、互換性を目的としています。著作権で保護されたソフトウェア、ファームウェア、暗号鍵、プロプライエタリなライブラリを含んでおらず、配布もせず、必要ともしません。このプロジェクトで使用するバイナリが、適用される法律とそれぞれのライセンス条項に従って入手・使用されていることを確認する責任は、ユーザーにあります。

Ryty は独立したプロジェクトであり、Sony Interactive Entertainment と提携しておらず、その認可や支持も受けていません。「PlayStation」と「PS5」は Sony Interactive Entertainment Inc. の商標です。

## ライセンス

このプロジェクトは GNU General Public License version 2 only のもとでライセンスされています。
