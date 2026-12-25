# Platform support

- Open when looking up whether a target triple exists, which tier it has and whether it supports `std` and host tools. [Target lists by tier](target-lists/INDEX.md).
- Open when the target triple contains `linux` and is not Android or OpenHarmony: glibc, musl and uClibc systems on Arm, MIPS, PowerPC, RISC-V, s390x, LoongArch, m68k, C-SKY or Hexagon, or an x86-64 sanitizer target. [Linux targets](linux/INDEX.md).
- Open when building for Windows with MSVC, GNU or LLVM tools, for Windows 7, UWP or Arm64EC, for Cygwin, or for UEFI firmware. [Windows, UEFI and Cygwin targets](windows-and-uefi/INDEX.md).
- Open when building for macOS, iOS, iPadOS, Mac Catalyst, tvOS, watchOS or visionOS, their simulators, or `arm64e`. [Apple targets](apple/INDEX.md).
- Open when compiling Rust to WebAssembly and choosing or using a `wasm32` or `wasm64` target: browser, WASI, Emscripten or WALI. [WebAssembly targets](webassembly/INDEX.md).
- Open when the target runs Android, OpenHarmony, Fuchsia, FreeBSD, NetBSD, OpenBSD, illumos, Solaris, AIX, QNX, VxWorks, LynxOS, Hurd, Redox, HelenOS, Hermit, Managarm, Motor OS or Trusty. [Operating systems besides Linux, Windows and Apple's: Android, OpenHarmony, Fuchsia, BSD, Solaris and QNX](bsd-and-unix/INDEX.md).
- Open when the target is a microcontroller, kernel, firmware, GPU, BPF, SGX enclave, real-time system or game console: `*-none-*`, `avr`, `espidf`, `nuttx`, `rtems`, `xtensa`, `qurt`, `nvptx64`, `amdgcn`, 3DS, PS3, PSX, Vita, Switch. [Bare-metal, embedded, real-time, enclave, GPU and console targets](bare-metal-and-consoles/INDEX.md).
- Open when proposing, documenting, promoting or removing a target in the Rust project. [Target Tier Policy](tier-policy/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
