# CI

Ryty runs two CI stacks side by side: `CI.yml`, the workflow that builds,
tests and packages what users download, and the AnyPS5-derived repository
workflows that validate the ported library tree, drive the progress site and
package the library releases.

## CI.yml (the build workflow)

Detailed behaviour is documented in [`ci/README.txt`](../../ci/README.txt);
the short version:

* **linux** (ubuntu-24.04): Qt 6.8.2 via `install-qt-action`, the
  `linux-release` preset with ccache compiler launchers, the full `ctest`
  suite (Vulkan via lavapipe, `ANYPS5_REQUIRE_VULKAN=1`, the audio
  development files installed for the ported AnyPS5 tests), the GUI bundled
  into a self-contained AppImage with the Qt6 runtime embedded, a headless
  smoke test, and a zip with the CLI + AppImage.
* **windows** (windows-2022, MSYS2 UCRT64): the `windows-release` preset,
  the full `ctest` suite, the GUI packaged with `windeployqt6` (every Qt6
  DLL/plugin next to `ryty-gui.exe`), a zip with the CLI + GUI bundle.
* **macos-x86_64** (macos-15-intel): the `macos-release` preset with the
  Metal bridge, the full `ctest` suite (including the Mach-O ad-hoc
  signature validation), and a zip with the CLI **and** the
  self-contained `ryty-gui.app` (macdeployqt bundle, ad-hoc signed). The
  full runtime build is x86-64 by design - PS4/PS5 guest code is x86-64 and
  runs through Rosetta 2 on Apple Silicon - so this zip is what every
  macOS user runs, on Intel and Apple Silicon Macs alike.
* **macos-arm64** (macos-15): the relinker build stays native, so this leg
  builds and tests the native arm64 CLI (`ANYPS5_RELINKER_ONLY`) and ships
  it as its own zip. The checkout deliberately skips the submodules, which
  also guards the graceful degradation path.
* **linux-cli** (ubuntu-24.04, no Qt): builds the `linux-release-cli`
  preset to guard the graceful GUI skip.

Since 2.3.0 macOS support is doubled: two legs instead of one, one zip per
architecture (`Ryty-<ver>-macos-arm64.zip` and
`Ryty-<ver>-macos-x86_64.zip`), and the GUI shipping on macOS next to the
CLI. Every push and pull request produces artifacts; `v*` tags additionally
attach the platform zips to the GitHub release.

## The AnyPS5-derived workflows

These were ported with the library tree and keep their upstream file
headers: `build.yml` (the full validation matrix - relinker builds on GCC
and Clang across Linux and macOS, sanitizers, the full self-hosted Linux
suite behind the `SELF_HOSTED_LINUX_RUNNERS` repository variable opt-in),
`release.yml`, `sanitizers.yml`, `windows-msys2.yml` (daily MSYS2 toolchain
canary), `conventions.yml`, the progress workflows
(`progress-report.yml`, `progress-comment.yml`, `pages-progress.yml`),
`pages.yml` (publishes the web studio and the live progress site), and the
pull-request hygiene workflows (`pr-*`, labels, conflicts, intake).

Deliberately **not** ported (the wasm web converter and its fixtures did not
come over): `emscripten-libraries.yml`, `web-tests.yml` and
`web-release-tools.yml`. The Pages workflow therefore assembles the web
studio from `demo/web` directly instead of building the wasm converter.

Ryty-specific on top of those: `readme-progress.yml` runs daily at 05:23
UTC, measures `main` with `tools/progress.py` and rewrites the live
progress block between the `PROGRESS:START`/`PROGRESS:END` markers in
README.md (`tools/update_readme_progress.py`), committing the refreshed
block as `github-actions[bot]` with `[skip ci]` so the README-only commit
does not trigger the build workflows. The run commits nothing when the
block is already current.

## Release flow

Two workflows attach files to the same `v*` release and cooperate on
order:

* `CI.yml` publishes the platform zips (Linux, Windows, macOS x86_64,
  macOS arm64) through `softprops/action-gh-release`, which creates the
  release when missing and appends assets when it exists.
* `release.yml` builds and tests the full runtime on Linux and Windows,
  packages the patched PRX libraries, the relinker binaries, the headers
  and the user documentation, and attaches them. Its publish step accepts
  every release state: it creates the draft release when missing, refreshes
  its own draft via the marker comment, and attaches the library packages
  to an already-published release (when `CI.yml` won the race) instead of
  failing. Its asset check is a subset check for the same reason - the
  release legitimately carries both workflows' files.

The 2.3.0 release (dated 2027-01-01) is expected to carry, per tag: the
four `Ryty-<ver>-<platform>.zip` GUI bundles from `CI.yml` plus the
`prx-*`, `relinker-*` and `prx-headers-*` packages and the documentation
zip from `release.yml`.
