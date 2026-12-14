[English](../../README.md) | **Português (Brasil)** | [Español](README.es.md) | [Català](README.ca.md) | [Italiano](README.it.md) | [简体中文](README.zh-CN.md) | [Русский](README.ru.md) | [Bahasa Indonesia](README.id.md) | [Polski](README.pl.md) | [日本語](README.ja.md) | [العربية](README.ar.md) | [Ελληνικά](README.el.md) | [Türkçe](README.tr.md) | [עברית](README.he.md)

# Sobre

Porte automático de executáveis de PlayStation 5 e PlayStation 4 para binários nativos de Linux, Windows e macOS (alvo experimental para iOS incluído).

O Ryty é um fork do AnyPS5 - veja os agradecimentos no README principal.

Inclui um [relinker](../../core/relinker) que converte o executável para o formato nativo do sistema de destino e implementações das [bibliotecas prx do sistema](../../core/libs/prx) adequadas para linkagem dinâmica. Sem emulação nem processo de runtime separado.

[Uso](USAGE.md), [Instruções de build](../dev/BUILD.md), [Arquitetura](../dev/ARCHITECTURE.md), [Dívida técnica do projeto](../dev/TechnicalDebt.md), [convenções de estilo de código](../dev/CONVENTIONS.md), [como contribuir](../../CONTRIBUTING.md)

## Status

[![libraries](https://aarvsn.github.io/Ryty/badge-libraries.svg)](https://aarvsn.github.io/Ryty/progress.html) [![RDNA2 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders.svg)](https://aarvsn.github.io/Ryty/progress.html) [![gfx1013 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders-gfx1013.svg)](https://aarvsn.github.io/Ryty/progress.html) [![implemented in 7 days](https://aarvsn.github.io/Ryty/badge-week.svg)](https://aarvsn.github.io/Ryty/history.html)

[![progress map](https://aarvsn.github.io/Ryty/progress.svg)](https://aarvsn.github.io/Ryty/progress.html)

[Histórico de progresso](https://aarvsn.github.io/Ryty/history.html)

<sub>* Bibliotecas do sistema: porcentagem das funções conhecidas pelo projeto até agora (declaradas em [core/libs/prx](../../core/libs/prx)), não de todas as funções de sistema do PS5. O total cresce à medida que mais funções são declaradas.</sub>

Estados não suportados ou inesperados lançam uma exceção C++, normalmente `std::runtime_error`. Uma exceção que nada captura imprime seu `what()` no stderr e encerra o processo.

O [recompilador de shaders](../../core/shader/recompiler/Recompiler.cpp) produz SPIR-V com sucesso (validado via [Spirv-Tools](../../3rdparty/SPIRV-Tools) quando compilado com `ANYPS5_ENABLE_SPIRV_TOOLS`).

## Compatibilidade

O status de cada jogo e os relatórios de teste ficam nas discussões do GitHub, uma thread por título. Veja a [lista de compatibilidade de jogos](COMPATIBILITY.md) para os jogos testados e os problemas conhecidos.

## Mapeamento de entrada

Controles mapeados pelo SDL são suportados, incluindo analógicos e gatilhos. Os controles de teclado e mouse podem ser configurados com um arquivo `ryty-input.ini`. Veja [mapeamento de entrada](INPUT_MAPPING.md) para os dispositivos suportados e o formato de configuração.

## Aviso legal

Este projeto destina-se a fins de interoperabilidade, pesquisa, preservação e compatibilidade. Ele não inclui, distribui nem exige software protegido por direitos autorais, firmware, chaves criptográficas ou bibliotecas proprietárias. Os usuários são responsáveis por garantir que quaisquer binários usados com este projeto sejam obtidos e utilizados de acordo com as leis aplicáveis e os respectivos termos de licença.

O Ryty é um projeto independente e não é afiliado, autorizado nem endossado pela Sony Interactive Entertainment. "PlayStation" e "PS5" são marcas registradas da Sony Interactive Entertainment Inc.

## Licença

Este projeto é licenciado sob a GNU General Public License versão 2 apenas.
