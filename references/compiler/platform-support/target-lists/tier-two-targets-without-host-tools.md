# Tier 2 without Host Tools: the targets

**NOTE:** The `rust-docs` component is not usually built for tier 2 targets,
so Rustup may install the documentation for a similar tier 1 target instead.

target | std | notes
-------|:---:|-------
[`aarch64-apple-ios`](../apple/apple-ios-maintainers-and-requirements.md) | ✓ | ARM64 iOS
[`aarch64-apple-ios-macabi`](../apple/apple-ios-macabi.md) | ✓ | Mac Catalyst on ARM64
[`aarch64-apple-ios-sim`](../apple/apple-ios-maintainers-and-requirements.md) | ✓ | Apple iOS Simulator on ARM64
[`aarch64-apple-tvos`](../apple/apple-tvos.md) | ✓ | ARM64 tvOS
[`aarch64-apple-tvos-sim`](../apple/apple-tvos.md) | ✓ | ARM64 tvOS Simulator
[`aarch64-apple-visionos`](../apple/apple-visionos.md) | ✓ | ARM64 Apple visionOS
[`aarch64-apple-visionos-sim`](../apple/apple-visionos.md) | ✓ | ARM64 Apple visionOS Simulator
[`aarch64-apple-watchos`](../apple/apple-watchos.md) | ✓ | ARM64 Apple WatchOS
[`aarch64-apple-watchos-sim`](../apple/apple-watchos.md) | ✓ | ARM64 Apple WatchOS Simulator
[`aarch64-linux-android`](../bsd-and-unix/linux-android-and-linux-androideabi.md) | ✓ | ARM64 Android
[`aarch64-unknown-fuchsia`](../bsd-and-unix/fuchsia/maintainers-and-requirements.md) | ✓ | ARM64 Fuchsia
[`aarch64-unknown-none`](../bare-metal-and-consoles/aarch64-unknown-none-and-softfloat.md) | * | Bare ARM64, hardfloat
[`aarch64-unknown-none-softfloat`](../bare-metal-and-consoles/aarch64-unknown-none-and-softfloat.md) | * | Bare ARM64, softfloat
[`aarch64-unknown-uefi`](../windows-and-uefi/unknown-uefi/maintainers-and-requirements.md) | ? | ARM64 UEFI
[`arm-linux-androideabi`](../bsd-and-unix/linux-android-and-linux-androideabi.md) | ✓ | Armv6 Android
`arm-unknown-linux-musleabi` | ✓ | Armv6 Linux with musl 1.2.5
`arm-unknown-linux-musleabihf` | ✓ | Armv6 Linux with musl 1.2.5, hardfloat
[`arm64ec-pc-windows-msvc`](../windows-and-uefi/arm64ec-pc-windows-msvc.md) | ✓ | Arm64EC Windows MSVC
[`armv5te-unknown-linux-gnueabi`](../linux/arm-linux/armv5te-unknown-linux-gnueabi.md) | ✓ | Armv5TE Linux (kernel 4.4+, glibc 2.23)
`armv5te-unknown-linux-musleabi` | ✓ | Armv5TE Linux with musl 1.2.5
[`armv7-linux-androideabi`](../bsd-and-unix/linux-android-and-linux-androideabi.md) | ✓ | Armv7-A Android
[`armv7-unknown-linux-gnueabi`](../linux/arm-linux/armv7-unknown-linux-gnueabi-and-gnueabihf.md) | ✓ | Armv7-A Linux (kernel 4.15+, glibc 2.27)
`armv7-unknown-linux-musleabi` | ✓ | Armv7-A Linux with musl 1.2.5
`armv7-unknown-linux-musleabihf` | ✓ | Armv7-A Linux with musl 1.2.5, hardfloat
[`armv7a-none-eabi`](../bare-metal-and-consoles/arm-none-eabi/armv7a-none-eabi-and-thumbv7a-none-eabi.md) | * | Bare Armv7-A
[`armv7a-none-eabihf`](../bare-metal-and-consoles/arm-none-eabi/armv7a-none-eabi-and-thumbv7a-none-eabi.md) | * | Bare Armv7-A, hardfloat
[`armv7r-none-eabi`](../bare-metal-and-consoles/arm-none-eabi/armv7r-none-eabi-and-thumbv7r-none-eabi.md) | * | Bare Armv7-R
[`armv7r-none-eabihf`](../bare-metal-and-consoles/arm-none-eabi/armv7r-none-eabi-and-thumbv7r-none-eabi.md) | * | Bare Armv7-R, hardfloat
[`armv8r-none-eabihf`](../bare-metal-and-consoles/arm-none-eabi/armv8r-none-eabihf-and-thumbv8r-none-eabihf.md) | * | Bare Armv8-R, hardfloat
[`thumbv7a-none-eabi`](../bare-metal-and-consoles/arm-none-eabi/armv7a-none-eabi-and-thumbv7a-none-eabi.md) | * | Thumb-mode Bare Armv7-A
[`thumbv7a-none-eabihf`](../bare-metal-and-consoles/arm-none-eabi/armv7a-none-eabi-and-thumbv7a-none-eabi.md) | * | Thumb-mode Bare Armv7-A, hardfloat
[`thumbv7r-none-eabi`](../bare-metal-and-consoles/arm-none-eabi/armv7r-none-eabi-and-thumbv7r-none-eabi.md) | * | Thumb-mode Bare Armv7-R
[`thumbv7r-none-eabihf`](../bare-metal-and-consoles/arm-none-eabi/armv7r-none-eabi-and-thumbv7r-none-eabi.md) | * | Thumb-mode Bare Armv7-R, hardfloat
[`thumbv8r-none-eabihf`](../bare-metal-and-consoles/arm-none-eabi/armv8r-none-eabihf-and-thumbv8r-none-eabihf.md) | * | Thumb-mode Bare Armv8-R, hardfloat
`i586-unknown-linux-gnu` | ✓ | 32-bit Linux (kernel 3.2+, glibc 2.17, original Pentium) [^x86_32-floats-x87]
`i586-unknown-linux-musl` | ✓ | 32-bit Linux (musl 1.2.5, original Pentium) [^x86_32-floats-x87]
[`i686-linux-android`](../bsd-and-unix/linux-android-and-linux-androideabi.md) | ✓ | 32-bit x86 Android ([Pentium 4 plus various extensions](https://developer.android.com/ndk/guides/abis.html#x86)) [^x86_32-floats-return-ABI]
[`i686-pc-windows-gnu`](../windows-and-uefi/windows-gnu.md) | ✓ | 32-bit MinGW (Windows 10+, Windows Server 2016+, Pentium 4) [^x86_32-floats-return-ABI] [^win32-msvc-alignment]
[`i686-pc-windows-gnullvm`](../windows-and-uefi/windows-gnullvm.md) | ✓ | 32-bit x86 MinGW (Windows 10+, Pentium 4), LLVM ABI [^x86_32-floats-return-ABI]
[`i686-unknown-freebsd`](../bsd-and-unix/unknown-freebsd.md) | ✓ | 32-bit x86 FreeBSD (Pentium 4) [^x86_32-floats-return-ABI]
`i686-unknown-linux-musl` | ✓ | 32-bit Linux with musl 1.2.5 (Pentium 4) [^x86_32-floats-return-ABI]
[`i686-unknown-uefi`](../windows-and-uefi/unknown-uefi/maintainers-and-requirements.md) | ? | 32-bit UEFI (Pentium 4, softfloat) [^win32-msvc-alignment]
[`loongarch32-unknown-none`](../bare-metal-and-consoles/loongarch-unknown-none-maintainers-and-requirements.md) | * | LoongArch32 Bare-metal (ILP32D ABI)
[`loongarch32-unknown-none-softfloat`](../bare-metal-and-consoles/loongarch-unknown-none-maintainers-and-requirements.md) | * | LoongArch32 Bare-metal (ILP32S ABI)
[`loongarch64-unknown-none`](../bare-metal-and-consoles/loongarch-unknown-none-maintainers-and-requirements.md) | * | LoongArch64 Bare-metal (LP64D ABI)
[`loongarch64-unknown-none-softfloat`](../bare-metal-and-consoles/loongarch-unknown-none-maintainers-and-requirements.md) | * | LoongArch64 Bare-metal (LP64S ABI)
[`nvptx64-nvidia-cuda`](../bare-metal-and-consoles/nvptx64-nvidia-cuda.md) | * | --emit=asm generates PTX code that [runs on NVIDIA GPUs](https://github.com/japaric-archived/nvptx#targets)
[`riscv32i-unknown-none-elf`](../bare-metal-and-consoles/riscv32i-im-ima-imc-imfc-imac-imafc-unknown-none-elf.md) | * | Bare RISC-V (RV32I ISA)
[`riscv32im-unknown-none-elf`](../bare-metal-and-consoles/riscv32i-im-ima-imc-imfc-imac-imafc-unknown-none-elf.md) | * | Bare RISC-V (RV32IM ISA)
[`riscv32imac-unknown-none-elf`](../bare-metal-and-consoles/riscv32i-im-ima-imc-imfc-imac-imafc-unknown-none-elf.md) | * | Bare RISC-V (RV32IMAC ISA)
[`riscv32imafc-unknown-none-elf`](../bare-metal-and-consoles/riscv32i-im-ima-imc-imfc-imac-imafc-unknown-none-elf.md) | * | Bare RISC-V (RV32IMAFC ISA)
[`riscv32imc-unknown-none-elf`](../bare-metal-and-consoles/riscv32i-im-ima-imc-imfc-imac-imafc-unknown-none-elf.md) | * | Bare RISC-V (RV32IMC ISA)
[`riscv64a23-unknown-linux-gnu`](../linux/riscv64a23-unknown-linux-gnu.md) | ✓ | RISC-V Linux (kernel 6.8.0+, glibc 2.39)
`riscv64gc-unknown-none-elf` | * | Bare RISC-V (RV64IMAFDC ISA)
`riscv64imac-unknown-none-elf` | * | Bare RISC-V (RV64IMAC ISA)
`sparc64-unknown-linux-gnu` | ✓ | SPARC Linux (kernel 4.4+, glibc 2.23)
[`s390x-unknown-none-softfloat`](../bare-metal-and-consoles/s390x-unknown-none-softfloat.md) | * | Bare S390x (softfloat ABI)
[`thumbv6m-none-eabi`](../bare-metal-and-consoles/arm-none-eabi/thumbv6m-none-eabi.md) | * | Bare Armv6-M
[`thumbv7em-none-eabi`](../bare-metal-and-consoles/arm-none-eabi/thumbv7em-none-eabi-and-thumbv7em-none-eabihf.md) | * | Bare Armv7E-M
[`thumbv7em-none-eabihf`](../bare-metal-and-consoles/arm-none-eabi/thumbv7em-none-eabi-and-thumbv7em-none-eabihf.md) | * | Bare Armv7E-M, hardfloat
[`thumbv7m-none-eabi`](../bare-metal-and-consoles/arm-none-eabi/thumbv7m-none-eabi.md) | * | Bare Armv7-M
[`thumbv7neon-linux-androideabi`](../bsd-and-unix/linux-android-and-linux-androideabi.md) | ✓ | Thumb2-mode Armv7-A Android with NEON
`thumbv7neon-unknown-linux-gnueabihf` | ✓ | Thumb2-mode Armv7-A Linux with NEON (kernel 4.4+, glibc 2.23)
[`thumbv8m.base-none-eabi`](../bare-metal-and-consoles/arm-none-eabi/thumbv8m-base-none-eabi.md) | * | Bare Armv8-M Baseline
[`thumbv8m.main-none-eabi`](../bare-metal-and-consoles/arm-none-eabi/thumbv8m-main-none-eabi.md) | * | Bare Armv8-M Mainline
[`thumbv8m.main-none-eabihf`](../bare-metal-and-consoles/arm-none-eabi/thumbv8m-main-none-eabi.md) | * | Bare Armv8-M Mainline, hardfloat
[`wasm32-unknown-emscripten`](../webassembly/wasm32-unknown-emscripten/maintainers-and-requirements.md) | ✓ | WebAssembly via Emscripten
[`wasm32-unknown-unknown`](../webassembly/wasm32-unknown-unknown/maintainers-and-requirements.md) | ✓ | WebAssembly
[`wasm32-wasip1`](../webassembly/wasm32-wasip1/maintainers-and-requirements.md) | ✓ | WebAssembly with WASIp1
[`wasm32-wasip1-threads`](../webassembly/wasm32-wasip1-threads/maintainers-and-requirements.md) | ✓ | WebAssembly with WASI Preview 1 and threads
[`wasm32-wasip2`](../webassembly/wasm32-wasip2.md) | ✓ | WebAssembly with WASIp2
[`wasm32-wasip3`](../webassembly/wasm32-wasip3/maintainers-and-requirements.md) | ✓ | WebAssembly with WASIp3
[`wasm32v1-none`](../webassembly/wasm32v1-none-requirements-and-rationale.md) | * | WebAssembly limited to 1.0 features and no imports
[`x86_64-apple-ios`](../apple/apple-ios-maintainers-and-requirements.md) | ✓ | 64-bit x86 iOS
[`x86_64-apple-ios-macabi`](../apple/apple-ios-macabi.md) | ✓ | Mac Catalyst on x86_64
[`x86_64-fortanix-unknown-sgx`](../bare-metal-and-consoles/x86-64-fortanix-unknown-sgx.md) | ✓ | [Fortanix ABI](https://edp.fortanix.com/) for 64-bit Intel SGX
[`x86_64-linux-android`](../bsd-and-unix/linux-android-and-linux-androideabi.md) | ✓ | 64-bit x86 Android
[`x86_64-unknown-linux-gnuasan`](../linux/x86-64-unknown-linux-gnuasan.md) | ✓ | 64-bit Linux (kernel 3.2+, glibc 2.17+) with ASAN enabled by default
[`x86_64-unknown-linux-gnumsan`](../linux/x86-64-unknown-linux-gnumsan.md) | ✓ | 64-bit Linux (kernel 3.2+, glibc 2.17+) with MSAN enabled by default
[`x86_64-unknown-linux-gnutsan`](../linux/x86-64-unknown-linux-gnutsan.md) | ✓ | 64-bit Linux (kernel 3.2+, glibc 2.17+) with TSAN enabled by default
[`x86_64-unknown-fuchsia`](../bsd-and-unix/fuchsia/maintainers-and-requirements.md) | ✓ | 64-bit x86 Fuchsia
`x86_64-unknown-linux-gnux32` | ✓ | 64-bit Linux (x32 ABI) (kernel 4.15+, glibc 2.27)
[`x86_64-unknown-none`](../bare-metal-and-consoles/x86-64-unknown-none.md) | * | Freestanding/bare-metal x86_64, softfloat
[`x86_64-unknown-redox`](../bsd-and-unix/unknown-redox.md) | ✓ | Redox OS
[`x86_64-unknown-uefi`](../windows-and-uefi/unknown-uefi/maintainers-and-requirements.md) | ? | 64-bit UEFI

[^x86_32-floats-x87]: Floating-point support on `i586` targets is non-compliant: the `x87` registers and instructions used for these targets do not provide IEEE-754-compliant behavior, in particular when it comes to rounding and NaN payload bits. See [issue #114479](https://github.com/rust-lang/rust/issues/114479).
[^x86_32-floats-return-ABI]: Due to limitations of the C ABI, floating-point support on `i686` targets is non-compliant: floating-point return values are passed via an x87 register, so NaN payload bits can be lost. Functions with the default Rust ABI are not affected. See [issue #115567](https://github.com/rust-lang/rust/issues/115567).
[^win32-msvc-alignment]: Due to non-standard behavior of MSVC, native C code on this target can cause types with an alignment of more than 4 bytes to be incorrectly aligned to only 4 bytes (this affects, e.g., `u64` and `i64`). Rust applies some mitigations to reduce the impact of this issue, but this can still cause unsoundness due to unsafe code that (correctly) assumes that references are always properly aligned. See [issue #112480](https://github.com/rust-lang/rust/issues/112480).

Source: [`platform-support`](https://doc.rust-lang.org/1.100.1/rustc/platform-support.html#tier-2-without-host-tools).
