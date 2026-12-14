[English](../../README.md) | [Português (Brasil)](README.pt-BR.md) | [Español](README.es.md) | **Català** | [Italiano](README.it.md) | [简体中文](README.zh-CN.md) | [Русский](README.ru.md) | [Bahasa Indonesia](README.id.md) | [Polski](README.pl.md) | [日本語](README.ja.md) | [العربية](README.ar.md) | [Ελληνικά](README.el.md) | [Türkçe](README.tr.md) | [עברית](README.he.md)

# Sobre

Portat automàtic d'executables de PlayStation 5 i PlayStation 4 a binaris natius de Linux, Windows i macOS (més un objectiu experimental per a iOS).

El Ryty és un fork de AnyPS5 - vegeu els agraïments al README principal.

Inclou un [relinker](../../core/relinker) que converteix l'executable al format natiu del sistema de destinació i implementacions de les [biblioteques prx del sistema](../../core/libs/prx) aptes per a l'enllaçament dinàmic. Sense emulació ni un procés a part en temps d'execució.

[Ús](USAGE.md), [Instruccions de compilació](../dev/BUILD.md), [Arquitectura](../dev/ARCHITECTURE.md), [Deute tècnic del projecte](../dev/TechnicalDebt.md), [convencions d'estil de codi](../dev/CONVENTIONS.md), [com contribuir](../../CONTRIBUTING.md)

## Estat

[![libraries](https://aarvsn.github.io/Ryty/badge-libraries.svg)](https://aarvsn.github.io/Ryty/progress.html) [![RDNA2 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders.svg)](https://aarvsn.github.io/Ryty/progress.html) [![gfx1013 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders-gfx1013.svg)](https://aarvsn.github.io/Ryty/progress.html) [![implemented in 7 days](https://aarvsn.github.io/Ryty/badge-week.svg)](https://aarvsn.github.io/Ryty/history.html)

[![progress map](https://aarvsn.github.io/Ryty/progress.svg)](https://aarvsn.github.io/Ryty/progress.html)

[Historial de progrés](https://aarvsn.github.io/Ryty/history.html)

<sub>* Biblioteques del sistema: percentatge de les funcions que el projecte coneix fins ara (declarades a [core/libs/prx](../../core/libs/prx)), no de totes les funcions del sistema de la PS5. El total creix a mesura que es declaren més funcions.</sub>

Les situacions no suportades o inesperades llancen una excepció de C++, normalment `std::runtime_error`. Una excepció que no es captura imprimeix el seu `what()` a stderr i acaba el procés.

El [recompilador de shaders](../../core/shader/recompiler/Recompiler.cpp) genera SPIR-V correctament (validat amb [Spirv-Tools](../../3rdparty/SPIRV-Tools) quan es compila amb `ANYPS5_ENABLE_SPIRV_TOOLS`).

## Compatibilitat

L'estat de cada joc i els informes de proves són a les discussions de GitHub, un fil per títol. Vegeu la [llista de compatibilitat de jocs](COMPATIBILITY.md) per als jocs provats i els problemes coneguts.

## Assignació de controls

S'admeten els comandaments assignats per SDL, inclosos els sticks analògics i els gatells. Els controls de teclat i ratolí es poden configurar amb un fitxer `ryty-input.ini`. Consulta [assignació de controls](INPUT_MAPPING.md) per veure els dispositius admesos i el format de configuració.

## Avís legal

Aquest projecte té com a finalitat la interoperabilitat, la recerca, la preservació i la compatibilitat. No inclou, no distribueix ni requereix programari protegit per drets d'autor, firmware, claus criptogràfiques ni biblioteques propietàries. Els usuaris són responsables d'assegurar-se que qualsevol binari que facin servir amb aquest projecte s'obté i s'utilitza d'acord amb les lleis aplicables i els termes de llicència corresponents.

Ryty és un projecte independent i no està afiliat, autoritzat ni avalat per Sony Interactive Entertainment. "PlayStation" i "PS5" són marques comercials de Sony Interactive Entertainment Inc.

## Llicència

Aquest projecte té llicència GNU General Public License versió 2 únicament.
