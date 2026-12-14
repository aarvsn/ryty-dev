[English](../../README.md) | [Português (Brasil)](README.pt-BR.md) | **Español** | [Català](README.ca.md) | [Italiano](README.it.md) | [简体中文](README.zh-CN.md) | [Русский](README.ru.md) | [Bahasa Indonesia](README.id.md) | [Polski](README.pl.md) | [日本語](README.ja.md) | [العربية](README.ar.md) | [Ελληνικά](README.el.md) | [Türkçe](README.tr.md) | [עברית](README.he.md)

# Acerca de

Portado automático de ejecutables de PlayStation 5 y PlayStation 4 a binarios nativos de Linux, Windows y macOS (más un objetivo experimental para iOS).

Ryty es un fork de AnyPS5 - consulte los agradecimientos en el README principal.

Incluye un [relinker](../../core/relinker) que convierte el ejecutable al formato nativo del sistema de destino e implementaciones de las [bibliotecas prx del sistema](../../core/libs/prx) aptas para el enlazado dinámico. Sin emulación ni un proceso aparte en tiempo de ejecución.

[Uso](USAGE.md), [Instrucciones de compilación](../dev/BUILD.md), [Arquitectura](../dev/ARCHITECTURE.md), [Deuda técnica del proyecto](../dev/TechnicalDebt.md), [convenciones de estilo de código](../dev/CONVENTIONS.md), [cómo contribuir](../../CONTRIBUTING.md)

## Estado

[![libraries](https://aarvsn.github.io/Ryty/badge-libraries.svg)](https://aarvsn.github.io/Ryty/progress.html) [![RDNA2 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders.svg)](https://aarvsn.github.io/Ryty/progress.html) [![gfx1013 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders-gfx1013.svg)](https://aarvsn.github.io/Ryty/progress.html) [![implemented in 7 days](https://aarvsn.github.io/Ryty/badge-week.svg)](https://aarvsn.github.io/Ryty/history.html)

[![progress map](https://aarvsn.github.io/Ryty/progress.svg)](https://aarvsn.github.io/Ryty/progress.html)

[Historial de progreso](https://aarvsn.github.io/Ryty/history.html)

<sub>* Bibliotecas del sistema: porcentaje de las funciones conocidas por el proyecto hasta ahora (declaradas en [core/libs/prx](../../core/libs/prx)), no de todas las funciones del sistema de PS5. El total crece a medida que se declaran más funciones.</sub>

Las situaciones no soportadas o inesperadas lanzan una excepción de C++, normalmente `std::runtime_error`. Una excepción que no se captura imprime su `what()` en stderr y termina el proceso.

El [recompilador de shaders](../../core/shader/recompiler/Recompiler.cpp) produce SPIR-V correctamente (validado mediante [Spirv-Tools](../../3rdparty/SPIRV-Tools) cuando se compila con `ANYPS5_ENABLE_SPIRV_TOOLS`).

## Compatibilidad

El estado de cada juego y los informes de pruebas están en las discusiones de GitHub, un hilo por título. Consulte la [lista de compatibilidad de juegos](COMPATIBILITY.md) para ver los juegos probados y los problemas conocidos.

## Asignación de controles

Se admiten mandos mapeados por SDL, incluidos los sticks analógicos y los gatillos. Los controles de teclado y ratón se pueden configurar con un archivo `ryty-input.ini`. Consulta [asignación de controles](INPUT_MAPPING.md) para ver los dispositivos admitidos y el formato de configuración.

## Aviso legal

Este proyecto está destinado a fines de interoperabilidad, investigación, preservación y compatibilidad. No incluye, distribuye ni requiere software protegido por derechos de autor, firmware, claves criptográficas ni bibliotecas propietarias. Los usuarios son responsables de garantizar que cualquier binario utilizado con este proyecto se obtenga y utilice de acuerdo con las leyes aplicables y sus respectivos términos de licencia.

Ryty es un proyecto independiente y no está afiliado, autorizado ni respaldado por Sony Interactive Entertainment. "PlayStation" y "PS5" son marcas comerciales de Sony Interactive Entertainment Inc.

## Licencia

Este proyecto se distribuye bajo la licencia GNU General Public License, solo en su versión 2.
