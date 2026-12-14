# Ryty documentation

* [Building](user/BUILDING.md) - dependencies, presets and build targets.
* [Usage](user/USAGE.md) - CLI reference, options and the JSON report.
* [Input mapping](user/INPUT_MAPPING.md) - controller, keyboard and mouse
* [Run report](user/run-report.md) - what the ported runtime records about a run, where
  the report goes and how the privacy filter works.
  configuration for ported games.
* [Compatibility](user/COMPATIBILITY.md) - tested games.
* [Translations of the main README](user/README.pt-BR.md): 14 languages, linked from the
  language switcher on top of the [main README](../README.md).
* [RytyNet](user/RYTNET.md) - the experimental online-mode bridge.
* [macOS notes](user/MACOS.md) - the two Mach-O writers, signing, universal
  binaries, the Metal bridge and the experimental iOS targets.
* [Progress snapshot](progress/progress.html) - the committed snapshot of the
  library and shader coverage; the live page is published by the Pages
  workflow.
* [Porting pipeline](dev/PORTING_PIPELINE.md) - what the relinker does to an
  executable, step by step.
* [Instruction lowering](dev/INSTRUCTION_LOWERING.md) - how AMD-only
  instructions are lowered for Intel hosts, including the SHA extension
  suite and its verification suite.
* [GPU support](dev/GPU_SUPPORT.md) - vendor matrix, device selection and
  vendor awareness.
* [CI](dev/CI.md) - the build workflows and the bundled GUI packages.
* [Progress tracking](dev/PROGRESS.md) - how the badges, the progress map and
  the progress site are computed and published.
* [Conventions](dev/CONVENTIONS.md) - code style rules.
* [Technical debt](dev/TechnicalDebt.md) - known gaps and silent stubs.
