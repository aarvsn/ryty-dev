[English](../../README.md) | [Português (Brasil)](README.pt-BR.md) | [Español](README.es.md) | [Català](README.ca.md) | [Italiano](README.it.md) | [简体中文](README.zh-CN.md) | [Русский](README.ru.md) | **Bahasa Indonesia** | [Polski](README.pl.md) | [日本語](README.ja.md) | [العربية](README.ar.md) | [Ελληνικά](README.el.md) | [Türkçe](README.tr.md) | [עברית](README.he.md)

# Tentang

Porting otomatis eksekusi PlayStation 5 dan PlayStation 4 ke biner natif Linux, Windows, dan macOS (plus target iOS eksperimental).

Ryty adalah fork dari AnyPS5 - lihat ucapan terima kasih di README utama.

Berisi [relinker](../../core/relinker) yang mengubah executable ke format asli sistem tujuan, serta implementasi [library prx sistem](../../core/libs/prx) yang dapat ditautkan secara dinamis. Tanpa emulasi dan tanpa proses runtime terpisah.

[Penggunaan](USAGE.md), [Petunjuk build](../dev/BUILD.md), [Arsitektur](../dev/ARCHITECTURE.md), [Technical debt proyek](../dev/TechnicalDebt.md), [konvensi gaya kode](../dev/CONVENTIONS.md), [cara berkontribusi](../../CONTRIBUTING.md)

## Status

[![libraries](https://aarvsn.github.io/Ryty/badge-libraries.svg)](https://aarvsn.github.io/Ryty/progress.html) [![RDNA2 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders.svg)](https://aarvsn.github.io/Ryty/progress.html) [![gfx1013 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders-gfx1013.svg)](https://aarvsn.github.io/Ryty/progress.html) [![implemented in 7 days](https://aarvsn.github.io/Ryty/badge-week.svg)](https://aarvsn.github.io/Ryty/history.html)

[![progress map](https://aarvsn.github.io/Ryty/progress.svg)](https://aarvsn.github.io/Ryty/progress.html)

[Riwayat progres](https://aarvsn.github.io/Ryty/history.html)

<sub>* Library sistem: persentase dari fungsi yang sejauh ini dikenal proyek (dideklarasikan di [core/libs/prx](../../core/libs/prx)), bukan dari seluruh fungsi sistem PS5. Totalnya bertambah seiring makin banyak fungsi yang dideklarasikan.</sub>

Keadaan yang tidak didukung atau tidak terduga melempar exception C++, biasanya `std::runtime_error`. Exception yang tidak ditangkap mencetak `what()`-nya ke stderr dan mengakhiri proses.

[Shader recompiler](../../core/shader/recompiler/Recompiler.cpp) berhasil menghasilkan SPIR-V (divalidasi dengan [Spirv-Tools](../../3rdparty/SPIRV-Tools) bila di-build dengan `ANYPS5_ENABLE_SPIRV_TOOLS`).

## Kompatibilitas

Status permainan dan laporan pengujian berada di diskusi GitHub, satu utas per judul. Lihat [daftar kompatibilitas permainan](COMPATIBILITY.md) untuk permainan yang telah diuji dan masalah yang diketahui.

## Pemetaan input

Controller yang dipetakan oleh SDL didukung, termasuk stik analog dan trigger. Kontrol keyboard dan mouse dapat diatur dengan file `ryty-input.ini`. Lihat [pemetaan input](INPUT_MAPPING.md) untuk perangkat yang didukung dan format konfigurasinya.

## Penafian

Proyek ini ditujukan untuk interoperabilitas, riset, pelestarian, dan kompatibilitas. Proyek ini tidak menyertakan, mendistribusikan, atau memerlukan perangkat lunak berhak cipta, firmware, kunci kriptografi, maupun library proprietary. Pengguna bertanggung jawab memastikan bahwa setiap binary yang digunakan dengan proyek ini diperoleh dan digunakan sesuai hukum yang berlaku dan ketentuan lisensinya masing-masing.

Ryty adalah proyek independen dan tidak berafiliasi dengan, tidak diizinkan, maupun tidak didukung oleh Sony Interactive Entertainment. "PlayStation" dan "PS5" adalah merek dagang Sony Interactive Entertainment Inc.

## Lisensi

Proyek ini dilisensikan di bawah GNU General Public License versi 2 saja.
