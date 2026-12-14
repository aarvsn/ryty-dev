# macOS notes

Ryty ports PlayStation 4 and PlayStation 5 executables to native macOS
binaries. This page collects everything macOS-specific: the two output modes,
signing, bundles, universal binaries and the known limits of the experimental
iOS targets.

## Requirements

* macOS 11 or newer (the deployment target defaults to 11.0 and can be raised
  with `--macos-min`).
* Xcode command line tools for the `ryty` build; the Mach-O writer itself is
  plain C++ and needs no Apple frameworks.
* On Apple Silicon, ports run through Rosetta 2 - the guest code is x86-64.
  Install it once with `softwareupdate --install-rosetta --agree-to-license`.
* Building the full runtime libraries (the `.prx` set) on macOS produces
  x86-64 libraries for use with Rosetta; the relinker-only build runs natively
  on both architectures.

## The two macOS writers

Ryty ships two Mach-O writers and you can pick either per port:

| | classic writer (default) | dyld writer (`--macos-dyld`, 2.3.0) |
|---|---|---|
| Output | self-contained, pre-relocated x86-64 Mach-O | PIE x86-64 Mach-O driven by dyld |
| Relocations | applied statically while writing | real rebase/bind opcodes + export trie |
| TLS | host TLS block | `__thread_vars`/`__tlv_bootstrap` model |
| Bundled `sce_module` | converted as data | converted into Mach-O libraries (`@rpath`) |
| Signature | ad-hoc, page hashes, entitlements, hardened runtime | ad-hoc (AnyPS5 signer) |
| Extras | `--universal`, `--bundle`, `--ipa` (iOS family) | `--macos-fixed-base` |

```sh
# Classic: a single self-contained binary - the default.
ryty --macos in.bin game

# dyld-style: standard macOS layout; bundled modules become real libraries.
ryty --macos --macos-dyld in.bin game

# dyld-style with a fixed image base and a universal wrapper.
ryty --macos --macos-dyld --macos-fixed-base 0x10000000 --universal in.bin game
```

The dyld writer requires a position-independent input ELF (which is what games
ship). Entitlements and `--hardened-runtime` are exclusive to the classic
writer; the CLI rejects the combination up front.

## Universal binaries

`--universal` wraps the x86-64 port in a fat binary whose arm64 slice is a
tiny Rosetta launcher: it re-execs the guest slice through
`/usr/bin/arch -x86_64` using raw BSD syscalls, so the launcher itself needs
no dylibs at all. The result double-clicks on Apple Silicon and runs the
x86-64 guest under Rosetta.

## Signing

All Apple outputs are ad-hoc signed (a `CodeDirectory` with per-page SHA-256
hashes), so they launch under normal Gatekeeper rules on the build machine.
`--verify` re-computes every page hash of the embedded signature and checks
the `LC_BUILD_VERSION` platform and deployment target, `MH_PIE` on arm64
slices and the CodeDirectory identifier.

Options:

* `--identifier com.example.game` - the CodeDirectory/bundle identifier
  (auto-derived from the output name and sanitized when omitted).
* `--entitlements file.plist` or `--entitlements-template <preset>` with the
  presets `macos-app-sandbox`, `macos-jit`, `ios-device`, `ios-debug`.
* `--hardened-runtime` - sets `CS_RUNTIME` in the CodeDirectory.

To distribute outside your machine, re-sign with a Developer ID:

```sh
codesign --force --deep --options runtime --sign "Developer ID Application: ..."
```

## .app bundles

`--bundle` writes a `.app` skeleton around the port (`Info.plist`,
`PkgInfo`, the ported binary under `Contents/MacOS/`, the converted
`sce_module` libraries under `Contents/libs/`). Combined with `--universal`
this is the double-clickable form of a port.

## The Metal bridge

The `ryty_metal` static library (linked into the CLI on Apple hosts) exposes
a small `RytyMetal*` C ABI over MetalKit views, command queues, pipelines and
textures so ported GPU code has a native path to present. It reports the Ryty
release as its capability value (`RytyMetalGetDeviceCapabilities`, 2.3.0 ->
`0x00020300`). Non-Apple hosts compile the same headers as stubs.

## Experimental iOS family

* `--target ios` produces a signed arm64 guest container (16 KB alignment,
  entitlements embedded in the arm64 signature, `__GUEST` payload).
* `--target ios-sim` declares `LC_BUILD_VERSION` platform 7 so the container
  runs in Xcode's simulators; no provisioning needed.
* `--bundle`/`--ipa` package the container as an installable `.app`/`.ipa`
  with `--provision dev.mobileprovision` validation.

## Troubleshooting

* **"Host CPU is Intel"** - that warning comes from the Linux/Windows Intel
  lowering path and does not apply to Apple Silicon; the ported code is
  x86-64 regardless of the host.
* **Gatekeeper blocks a downloaded port** - remove the quarantine attribute:
  `xattr -dr com.apple.quarantine Game.app`.
* **Rosetta not installed** - `softwareupdate --install-rosetta
  --agree-to-license`.
* **The dyld writer rejects a non-PIE input** - the dyld-style output needs a
  position-independent ELF; use the classic writer for static executables.
