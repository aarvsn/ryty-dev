[English](../../README.md) | [Português (Brasil)](README.pt-BR.md) | [Español](README.es.md) | [Català](README.ca.md) | **Italiano** | [简体中文](README.zh-CN.md) | [Русский](README.ru.md) | [Bahasa Indonesia](README.id.md) | [Polski](README.pl.md) | [日本語](README.ja.md) | [العربية](README.ar.md) | [Ελληνικά](README.el.md) | [Türkçe](README.tr.md) | [עברית](README.he.md)

# Informazioni

Porting automatico di eseguibili PlayStation 5 e PlayStation 4 su binari nativi Linux, Windows e macOS (più un target sperimentale per iOS).

Ryty è un fork di AnyPS5 - si vedano i ringraziamenti nel README principale.

Include un [relinker](../../core/relinker) che converte l'eseguibile nel formato nativo del sistema di destinazione e implementazioni delle [librerie prx di sistema](../../core/libs/prx) adatte al linking dinamico. Nessuna emulazione o processo di runtime separato.

[Utilizzo](USAGE.md), [Istruzioni di compilazione](../dev/BUILD.md), [Architettura](../dev/ARCHITECTURE.md), [Debito tecnico del progetto](../dev/TechnicalDebt.md), [convenzioni sullo stile del codice](../dev/CONVENTIONS.md), [come contribuire](../../CONTRIBUTING.md)

## Stato

[![libraries](https://aarvsn.github.io/Ryty/badge-libraries.svg)](https://aarvsn.github.io/Ryty/progress.html) [![RDNA2 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders.svg)](https://aarvsn.github.io/Ryty/progress.html) [![gfx1013 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders-gfx1013.svg)](https://aarvsn.github.io/Ryty/progress.html) [![implemented in 7 days](https://aarvsn.github.io/Ryty/badge-week.svg)](https://aarvsn.github.io/Ryty/history.html)

[![progress map](https://aarvsn.github.io/Ryty/progress.svg)](https://aarvsn.github.io/Ryty/progress.html)

[Cronologia dei progressi](https://aarvsn.github.io/Ryty/history.html)

<sub>* Librerie di sistema: percentuale delle funzioni note al progetto fino ad ora (dichiarate in [core/libs/prx](../../core/libs/prx)), non di tutte le funzioni di sistema di PS5. Il totale cresce man mano che vengono dichiarate più funzioni.</sub>

Gli stati non supportati o imprevisti lanciano un'eccezione C++, di solito `std::runtime_error`. Un'eccezione che nessuno cattura stampa il suo `what()` su stderr e termina il processo.

Il [recompilatore di shader](../../core/shader/recompiler/Recompiler.cpp) genera con successo codice SPIR-V (validato tramite [Spirv-Tools](../../3rdparty/SPIRV-Tools) se compilato con `ANYPS5_ENABLE_SPIRV_TOOLS`).

## Compatibilità

Lo stato di ogni gioco e i rapporti di prova si trovano nelle discussioni GitHub, un thread per titolo. Si veda la [lista di compatibilità dei giochi](COMPATIBILITY.md) per i giochi testati e i problemi noti.

## Mappatura dei comandi

I controller con mappatura SDL sono supportati, comprese levette analogiche e grilletti. I controlli con tastiera e mouse possono essere configurati tramite un file `ryty-input.ini`. Consulta la [mappatura dei comandi](INPUT_MAPPING.md) per i dispositivi supportati e il formato di configurazione.

## Clausola di esclusione della responsabilità

Questo progetto è destinato a scopi di interoperabilità, ricerca, conservazione e compatibilità. Non include, distribuisce né richiede software protetto da copyright, firmware, chiavi crittografiche o librerie proprietarie. Gli utenti sono responsabili di garantire che tutti i file binari utilizzati con questo progetto siano ottenuti e utilizzati in conformità con le leggi applicabili e i rispettivi termini di licenza.

Ryty è un progetto indipendente e non è affiliato, autorizzato o approvato da Sony Interactive Entertainment. "PlayStation" e "PS5" sono marchi registrati di Sony Interactive Entertainment Inc.

## Licenza

Questo progetto è concesso in licenza esclusivamente sotto la GNU General Public License versione 2.
