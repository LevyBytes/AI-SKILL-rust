# Windows, UEFI and Cygwin targets

- Open when writing UEFI applications, drivers or boot loaders. [`*-unknown-uefi`](unknown-uefi/INDEX.md).
- Open when building Windows 11 programs on Arm that mix AArch64 and x86-64 code in one process. [`arm64ec-pc-windows-msvc`](arm64ec-pc-windows-msvc.md).
- Open when building for Windows with Visual Studio tools: supported Windows and compiler versions, calling conventions, debug information and cross-compiling. [`*-pc-windows-msvc`](pc-windows-msvc.md).
- Open when building for Universal Windows Platform (UWP) apps with an MSVC toolchain. [`x86_64-uwp-windows-msvc`, `i686-uwp-windows-msvc`, `thumbv7a-uwp-windows-msvc` and `aarch64-uwp-windows-msvc`](uwp-windows-msvc.md).
- Open when building for Windows with MinGW-w64 GCC and Binutils, or choosing it over the MSVC target. [`*-windows-gnu`](windows-gnu.md).
- Open when building Windows programs with LLVM tools and the Universal C Runtime (UCRT) in place of GCC. [`*-windows-gnullvm`](windows-gnullvm.md).
- Open when building programs that must still run on Windows 7, with a GNU toolchain. [`*-win7-windows-gnu`](win7-windows-gnu.md).
- Open when building programs that must still run on Windows 7, with an MSVC toolchain. [`*-win7-windows-msvc`](win7-windows-msvc.md).
- Open when building Unix-only programs that run on Windows through the Cygwin emulation layer. [`x86_64-pc-cygwin`](x86-64-pc-cygwin.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
