# Tier 3 x86 targets

target | std | host | notes
-------|:---:|:----:|-------
[`i386-apple-ios`](../apple/apple-ios-maintainers-and-requirements.md) | ✓ |  | 32-bit x86 iOS (Penryn) [^x86_32-floats-return-ABI]
[`i586-unknown-netbsd`](../bsd-and-unix/unknown-netbsd-maintainers-and-requirements.md) | ✓ |  | 32-bit x86 (original Pentium) [^x86_32-floats-x87]
[`i586-unknown-redox`](../bsd-and-unix/unknown-redox.md) | ✓ |  | 32-bit x86 Redox OS (PentiumPro) [^x86_32-floats-x87]
[`i686-apple-darwin`](../apple/apple-darwin.md) | ✓ | ✓ | 32-bit macOS (10.12+, Sierra+, Penryn) [^x86_32-floats-return-ABI]
[`i686-oe-linux-gnu`](../linux/oe-linux-gnu.md) | ✓ |  | 32-bit x86 OpenEmbedded/Yocto Linux (GNU)
[`i686-pc-nto-qnx700`](../bsd-and-unix/qnx/maintainers-and-requirements.md) | * |  | 32-bit x86 QNX SDP 7.0 (Pentium 4) [^x86_32-floats-return-ABI]
`i686-unknown-haiku` | ✓ | ✓ | 32-bit Haiku (Pentium 4) [^x86_32-floats-return-ABI]
[`i686-unknown-helenos`](../bsd-and-unix/unknown-helenos.md) | ✓ |  | HelenOS IA-32 (see docs for pending issues)
[`i686-unknown-hurd-gnu`](../bsd-and-unix/i686-and-x86-64-unknown-hurd-gnu.md) | ✓ | ✓ | 32-bit GNU/Hurd (Pentium 4) [^x86_32-floats-return-ABI]
[`i686-unknown-netbsd`](../bsd-and-unix/unknown-netbsd-maintainers-and-requirements.md) | ✓ | ✓ | NetBSD/i386 (Pentium 4) [^x86_32-floats-return-ABI]
[`i686-unknown-openbsd`](../bsd-and-unix/unknown-openbsd.md) | ✓ | ✓ | 32-bit OpenBSD (Pentium 4) [^x86_32-floats-return-ABI]
`i686-uwp-windows-gnu` | ✓ |  | [^x86_32-floats-return-ABI]
[`i686-uwp-windows-msvc`](../windows-and-uefi/uwp-windows-msvc.md) | ✓ |  | [^x86_32-floats-return-ABI] [^win32-msvc-alignment]
[`i686-win7-windows-gnu`](../windows-and-uefi/win7-windows-gnu.md) | ✓ |  | 32-bit Windows 7 support [^x86_32-floats-return-ABI]
[`i686-win7-windows-msvc`](../windows-and-uefi/win7-windows-msvc.md) | ✓ |  | 32-bit Windows 7 support [^x86_32-floats-return-ABI] [^win32-msvc-alignment]
[`i686-wrs-vxworks`](../bsd-and-unix/wrs-vxworks.md) | ✓ |  | [^x86_32-floats-return-ABI]
[`x86_64-apple-tvos`](../apple/apple-tvos.md) | ✓ |  | x86 64-bit tvOS
[`x86_64-apple-watchos-sim`](../apple/apple-watchos.md) | ✓ |  | x86 64-bit Apple WatchOS simulator
[`x86_64-lynx-lynxos178`](../bsd-and-unix/lynxos178.md) |  |  | x86_64 LynxOS-178
[`x86_64-oe-linux-gnu`](../linux/oe-linux-gnu.md) | ✓ |  | x86 64-bit OpenEmbedded/Yocto Linux (GNU)
[`x86_64-pc-cygwin`](../windows-and-uefi/x86-64-pc-cygwin.md) | ✓ |  | 64-bit x86 Cygwin |
[`x86_64-pc-nto-qnx710`](../bsd-and-unix/qnx/maintainers-and-requirements.md) | ✓ |  | x86 64-bit QNX SDP 7.1 with default network stack (io-pkt) |
[`x86_64-pc-nto-qnx710_iosock`](../bsd-and-unix/qnx/maintainers-and-requirements.md) | ✓ |  | x86 64-bit QNX SDP 7.1 with new network stack (io-sock) |
[`x86_64-pc-qnx`](../bsd-and-unix/qnx/maintainers-and-requirements.md) | ✓ |  | x86 64-bit QNX SDP 8.0+ |
[`x86_64-unikraft-linux-musl`](../linux/unikraft-linux-musl.md) | ✓ |  | 64-bit Unikraft with musl 1.2.5
`x86_64-unknown-dragonfly` | ✓ | ✓ | 64-bit DragonFlyBSD
`x86_64-unknown-haiku` | ✓ | ✓ | 64-bit Haiku
[`x86_64-unknown-hermit`](../bsd-and-unix/unknown-hermit.md) | ✓ |  | x86_64 Hermit
[`x86_64-unknown-helenos`](../bsd-and-unix/unknown-helenos.md) | ✓ |  | x86_64 (amd64) HelenOS
[`x86_64-unknown-hurd-gnu`](../bsd-and-unix/i686-and-x86-64-unknown-hurd-gnu.md) | ✓ | ✓ | 64-bit GNU/Hurd
[`x86_64-unknown-l4re-uclibc`](../bare-metal-and-consoles/l4re-uclibc.md) | ✓ |  | x86_64 L4Re with uclibc
[`x86_64-unknown-linux-none`](../linux/x86-64-unknown-linux-none.md) | * |  | 64-bit Linux with no libc
[`x86_64-unknown-managarm-mlibc`](../bsd-and-unix/unknown-managarm-mlibc.md) | ? |  | x86_64 Managarm
[`x86_64-unknown-motor`](../bsd-and-unix/x86-64-unknown-motor.md) | ✓ |  | x86_64 Motor OS
[`x86_64-unknown-openbsd`](../bsd-and-unix/unknown-openbsd.md) | ✓ | ✓ | 64-bit OpenBSD
[`x86_64-unknown-trusty`](../bsd-and-unix/aarch64-and-armv7-unknown-trusty.md) | ✓ |  |
`x86_64-uwp-windows-gnu` | ✓ |  |
[`x86_64-uwp-windows-msvc`](../windows-and-uefi/uwp-windows-msvc.md) | ✓ |  |
[`x86_64-win7-windows-gnu`](../windows-and-uefi/win7-windows-gnu.md) | ✓ |  | 64-bit Windows 7 support
[`x86_64-win7-windows-msvc`](../windows-and-uefi/win7-windows-msvc.md) | ✓ | ✓ | 64-bit Windows 7 support
[`x86_64-wrs-vxworks`](../bsd-and-unix/wrs-vxworks.md) | ✓ |  |
[`x86_64h-apple-darwin`](../apple/x86-64h-apple-darwin.md) | ✓ | ✓ | macOS with late-gen Intel (at least Haswell)

[^x86_32-floats-return-ABI]: Due to limitations of the C ABI, floating-point support on `i686` targets is non-compliant: floating-point return values are passed via an x87 register, so NaN payload bits can be lost. Functions with the default Rust ABI are not affected. See [issue #115567](https://github.com/rust-lang/rust/issues/115567).
[^x86_32-floats-x87]: Floating-point support on `i586` targets is non-compliant: the `x87` registers and instructions used for these targets do not provide IEEE-754-compliant behavior, in particular when it comes to rounding and NaN payload bits. See [issue #114479](https://github.com/rust-lang/rust/issues/114479).
[^win32-msvc-alignment]: Due to non-standard behavior of MSVC, native C code on this target can cause types with an alignment of more than 4 bytes to be incorrectly aligned to only 4 bytes (this affects, e.g., `u64` and `i64`). Rust applies some mitigations to reduce the impact of this issue, but this can still cause unsoundness due to unsafe code that (correctly) assumes that references are always properly aligned. See [issue #112480](https://github.com/rust-lang/rust/issues/112480).

Source: [`platform-support`](https://doc.rust-lang.org/1.100.1/rustc/platform-support.html#tier-3).
