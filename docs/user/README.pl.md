[English](../../README.md) | [Português (Brasil)](README.pt-BR.md) | [Español](README.es.md) | [Català](README.ca.md) | [Italiano](README.it.md) | [简体中文](README.zh-CN.md) | [Русский](README.ru.md) | [Bahasa Indonesia](README.id.md) | **Polski** | [日本語](README.ja.md) | [العربية](README.ar.md) | [Ελληνικά](README.el.md) | [Türkçe](README.tr.md) | [עברית](README.he.md)

# O projekcie

Automatyczne portowanie plików wykonywalnych PlayStation 5 i PlayStation 4 na natywne pliki binarne Linux, Windows i macOS (plus eksperymentalny cel iOS).

Ryty jest forkiem projektu AnyPS5 - zobacz podziękowania w głównym README.

Zawiera [relinker](../../core/relinker), który konwertuje plik wykonywalny do natywnego formatu systemu docelowego, oraz implementacje [systemowych bibliotek prx](../../core/libs/prx) przystosowane do dynamicznego linkowania. Bez emulacji i bez osobnego procesu środowiska uruchomieniowego.

[Użycie](USAGE.md), [Instrukcja kompilacji](../dev/BUILD.md), [Architektura](../dev/ARCHITECTURE.md), [Dług techniczny projektu](../dev/TechnicalDebt.md), [konwencje stylu kodu](../dev/CONVENTIONS.md), [współtworzenie projektu](../../CONTRIBUTING.md)

## Stan prac

[![libraries](https://aarvsn.github.io/Ryty/badge-libraries.svg)](https://aarvsn.github.io/Ryty/progress.html) [![RDNA2 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders.svg)](https://aarvsn.github.io/Ryty/progress.html) [![gfx1013 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders-gfx1013.svg)](https://aarvsn.github.io/Ryty/progress.html) [![implemented in 7 days](https://aarvsn.github.io/Ryty/badge-week.svg)](https://aarvsn.github.io/Ryty/history.html)

[![progress map](https://aarvsn.github.io/Ryty/progress.svg)](https://aarvsn.github.io/Ryty/progress.html)

[Historia postępów](https://aarvsn.github.io/Ryty/history.html)

<sub>* Biblioteki systemowe: odsetek funkcji znanych dotąd projektowi (zadeklarowanych w [core/libs/prx](../../core/libs/prx)), a nie wszystkich funkcji systemowych PS5. Łączna liczba rośnie w miarę deklarowania kolejnych funkcji.</sub>

W nieobsługiwanych lub nieoczekiwanych stanach rzucany jest wyjątek C++, zwykle `std::runtime_error`. Nieprzechwycony wyjątek wypisuje komunikat z `what()` na stderr i kończy proces.

[Rekompilator shaderów](../../core/shader/recompiler/Recompiler.cpp) z powodzeniem generuje kod SPIR-V (weryfikowany za pomocą [Spirv-Tools](../../3rdparty/SPIRV-Tools) przy kompilacji z `ANYPS5_ENABLE_SPIRV_TOOLS`).

## Kompatybilność

Status każdego gry i raporty z testów znajdują się w dyskusjach GitHub, po jednym wątku na tytuł. Zobacz [listę kompatybilności gier](COMPATIBILITY.md) dla przetestowanych gier i znanych problemów.

## Mapowanie sterowania

Obsługiwane są kontrolery do gier zmapowane przez SDL, łącznie z gałkami analogowymi i spustami. Sterowanie klawiaturą i myszą można skonfigurować w pliku `ryty-input.ini`. Listę obsługiwanych urządzeń i format konfiguracji znajdziesz w dokumencie [mapowanie sterowania](INPUT_MAPPING.md).

## Zastrzeżenia

Ten projekt jest przeznaczony do celów interoperacyjności, badań, archiwizacji i kompatybilności. Nie zawiera, nie rozpowszechnia ani nie wymaga oprogramowania chronionego prawem autorskim, firmware'u, kluczy kryptograficznych ani bibliotek własnościowych. Użytkownicy odpowiadają za to, by każdy plik binarny, którego używają z tym projektem, został pozyskany i był wykorzystywany zgodnie z obowiązującym prawem oraz warunkami jego licencji.

Ryty jest niezależnym projektem. Nie jest powiązany z firmą Sony Interactive Entertainment ani przez nią autoryzowany czy popierany. „PlayStation” i „PS5” są znakami towarowymi Sony Interactive Entertainment Inc.

## Licencja

Ten projekt jest udostępniany na licencji GNU General Public License wyłącznie w wersji 2.
