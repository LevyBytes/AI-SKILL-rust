# Tier 3 Arm targets

target | std | host | notes
-------|:---:|:----:|-------
[`aarch64-kmc-solid_asp3`](../bare-metal-and-consoles/kmc-solid.md) | ✓ |  | ARM64 SOLID with TOPPERS/ASP3
[`aarch64-nintendo-switch-freestanding`](../bare-metal-and-consoles/aarch64-nintendo-switch-freestanding.md) | * |  | ARM64 Nintendo Switch, Horizon
[`aarch64-oe-linux-gnu`](../linux/oe-linux-gnu.md) | ✓ |  | ARM64 OpenEmbedded/Yocto Linux (GNU)
[`aarch64-unknown-helenos`](../bsd-and-unix/unknown-helenos.md) | ✓ |  | ARM64 HelenOS
[`aarch64-unknown-hermit`](../bsd-and-unix/unknown-hermit.md) | ✓ |  | ARM64 Hermit
[`aarch64-unknown-illumos`](../bsd-and-unix/aarch64-and-x86-64-unknown-illumos.md) | ✓ | ✓ | ARM64 illumos
[`aarch64-unknown-l4re-uclibc`](../bare-metal-and-consoles/l4re-uclibc.md) | ✓ |  | ARM64 L4Re with uclibc
`aarch64-unknown-linux-gnu_ilp32` | ✓ | ✓ | ARM64 Linux (ILP32 ABI)
[`aarch64-unknown-linux-pauthtest`](../linux/aarch64-unknown-linux-pauthtest/maintainers-and-requirements.md) | ✓ | ✓ | ARM64 PAC ELF ABI
[`aarch64-unknown-managarm-mlibc`](../bsd-and-unix/unknown-managarm-mlibc.md) | ? |  | ARM64 Managarm
[`aarch64-unknown-netbsd`](../bsd-and-unix/unknown-netbsd-maintainers-and-requirements.md) | ✓ | ✓ | ARM64 NetBSD
[`aarch64-unknown-nto-qnx700`](../bsd-and-unix/qnx/maintainers-and-requirements.md) | ? |  | ARM64 QNX SDP 7.0 |
[`aarch64-unknown-nto-qnx710`](../bsd-and-unix/qnx/maintainers-and-requirements.md) | ✓ |  | ARM64 QNX SDP 7.1 with default network stack (io-pkt) |
[`aarch64-unknown-nto-qnx710_iosock`](../bsd-and-unix/qnx/maintainers-and-requirements.md) | ✓ |  | ARM64 QNX SDP 7.1 with new network stack (io-sock) |
[`aarch64-unknown-qnx`](../bsd-and-unix/qnx/maintainers-and-requirements.md) | ✓ |  | ARM64 QNX SDP 8.0+ |
[`aarch64-unknown-nuttx`](../bare-metal-and-consoles/nuttx-elf.md) | ✓ |  | ARM64 with NuttX
[`aarch64-unknown-openbsd`](../bsd-and-unix/unknown-openbsd.md) | ✓ | ✓ | ARM64 OpenBSD
[`aarch64-unknown-redox`](../bsd-and-unix/unknown-redox.md) | ✓ |  | ARM64 Redox OS
[`aarch64-unknown-teeos`](../bare-metal-and-consoles/aarch64-unknown-teeos-maintainers-and-requirements.md) | ? |  | ARM64 TEEOS |
[`aarch64-unknown-trusty`](../bsd-and-unix/aarch64-and-armv7-unknown-trusty.md) | ✓ |  |
[`aarch64-uwp-windows-msvc`](../windows-and-uefi/uwp-windows-msvc.md) | ✓ |  |
[`aarch64-wrs-vxworks`](../bsd-and-unix/wrs-vxworks.md) | ✓ |  | ARM64 VxWorks OS
[`aarch64v8r-unknown-none`](../bare-metal-and-consoles/aarch64v8r-unknown-none-and-softfloat.md) | * | | Bare Armv8-R in AArch64 mode, hardfloat
[`aarch64v8r-unknown-none-softfloat`](../bare-metal-and-consoles/aarch64v8r-unknown-none-and-softfloat.md) | * | | Bare Armv8-R in AArch64 mode, softfloat
[`aarch64_be-unknown-hermit`](../bsd-and-unix/unknown-hermit.md) | ✓ |  | ARM64 Hermit (big-endian)
`aarch64_be-unknown-linux-gnu` | ✓ | ✓ | ARM64 Linux (big-endian)
`aarch64_be-unknown-linux-gnu_ilp32` | ✓ | ✓ | ARM64 Linux (big-endian, ILP32 ABI)
[`aarch64_be-unknown-linux-musl`](../linux/aarch64-be-unknown-linux-musl.md) | ✓ | ✓ | ARM64 Linux (big-endian) with musl-libc 1.2.5
[`aarch64_be-unknown-netbsd`](../bsd-and-unix/unknown-netbsd-maintainers-and-requirements.md) | ✓ | ✓ | ARM64 NetBSD (big-endian)
[`aarch64_be-unknown-none-softfloat`](../bare-metal-and-consoles/aarch64-be-unknown-none-softfloat.md) | * |  | Bare big-endian ARM64, softfloat
[`arm64_32-apple-watchos`](../apple/apple-watchos.md) | ✓ |  | Arm Apple WatchOS 64-bit with 32-bit pointers
[`arm64e-apple-darwin`](../apple/arm64e-apple-darwin.md)  | ✓ | ✓ | ARM64e Apple Darwin
[`arm64e-apple-ios`](../apple/arm64e-apple-ios.md) | ✓ |  | ARM64e Apple iOS
[`arm64e-apple-tvos`](../apple/arm64e-apple-tvos.md)  | ✓ |  | ARM64e Apple tvOS
[`armeb-unknown-linux-gnueabi`](../linux/arm-linux/armeb-unknown-linux-gnueabi.md) | ✓ | ? | Arm BE8 the default Arm big-endian architecture since [Armv6](https://developer.arm.com/documentation/101754/0616/armlink-Reference/armlink-Command-line-Options/--be8?lang=en).
[`armebv7r-none-eabi`](../bare-metal-and-consoles/arm-none-eabi/armebv7r-none-eabi-and-armebv7r-none-eabihf.md) | * |  | Bare Armv7-R, Big Endian
[`armebv7r-none-eabihf`](../bare-metal-and-consoles/arm-none-eabi/armebv7r-none-eabi-and-armebv7r-none-eabihf.md) | * |  | Bare Armv7-R, Big Endian, hardfloat
[`armv4t-none-eabi`](../bare-metal-and-consoles/arm-none-eabi/armv4t-none-eabi-thumbv4t-none-eabi.md) | * |  | Bare Armv4T
`armv4t-unknown-linux-gnueabi` | ? |  | Armv4T Linux
[`armv5te-none-eabi`](../bare-metal-and-consoles/arm-none-eabi/armv5te-none-eabi.md) | * |  | Bare Armv5TE
`armv5te-unknown-linux-uclibceabi` | ? |  | Armv5TE Linux with uClibc
[`armv6-none-eabi`](../bare-metal-and-consoles/arm-none-eabi/armv6-none-eabi-and-thumbv6-none-eabi.md) | * | | Bare Armv6
[`armv6-none-eabihf`](../bare-metal-and-consoles/arm-none-eabi/armv6-none-eabi-and-thumbv6-none-eabi.md) | * | | Bare Armv6, hardfloat
[`armv6-unknown-freebsd`](../bsd-and-unix/unknown-freebsd.md) | ✓ | ✓ | Armv6 FreeBSD
[`armv6-unknown-netbsd-eabihf`](../bsd-and-unix/unknown-netbsd-maintainers-and-requirements.md) | ✓ | ✓ | Armv6 NetBSD w/hard-float
[`armv6k-nintendo-3ds`](../bare-metal-and-consoles/armv6k-nintendo-3ds/maintainers-and-requirements.md) | ? |  | Armv6k Nintendo 3DS, Horizon (Requires devkitARM toolchain)
[`armv7-oe-linux-gnueabihf`](../linux/oe-linux-gnu.md) | ✓ |  | ARMv7 OpenEmbedded/Yocto Linux (GNU)
[`armv7-rtems-eabihf`](../bare-metal-and-consoles/armv7-rtems-eabihf.md) | ? |  | RTEMS OS for ARM BSPs
[`armv7-sony-vita-newlibeabihf`](../bare-metal-and-consoles/armv7-sony-vita-newlibeabihf.md) | ✓ |  | Armv7-A Cortex-A9 Sony PlayStation Vita (requires VITASDK toolchain)
[`armv7-unknown-freebsd`](../bsd-and-unix/unknown-freebsd.md) | ✓ | ✓ | Armv7-A FreeBSD
[`armv7-unknown-linux-uclibceabi`](../linux/arm-linux/armv7-unknown-linux-uclibceabi-maintainers-and-requirements.md) | ✓ | ✓ | Armv7-A Linux with uClibc, softfloat
[`armv7-unknown-linux-uclibceabihf`](../linux/arm-linux/armv7-unknown-linux-uclibceabihf.md) | ✓ | ? | Armv7-A Linux with uClibc, hardfloat
[`armv7-unknown-netbsd-eabihf`](../bsd-and-unix/unknown-netbsd-maintainers-and-requirements.md) | ✓ | ✓ | Armv7-A NetBSD w/hard-float
[`armv7-unknown-trusty`](../bsd-and-unix/aarch64-and-armv7-unknown-trusty.md) | ✓ |  |
[`armv7-wrs-vxworks-eabihf`](../bsd-and-unix/wrs-vxworks.md) | ✓ |  | Armv7-A for VxWorks
[`armv7a-kmc-solid_asp3-eabi`](../bare-metal-and-consoles/kmc-solid.md) | ✓ |  | ARM SOLID with TOPPERS/ASP3
[`armv7a-kmc-solid_asp3-eabihf`](../bare-metal-and-consoles/kmc-solid.md) | ✓ |  | ARM SOLID with TOPPERS/ASP3, hardfloat
[`armv7k-apple-watchos`](../apple/apple-watchos.md) | ✓ |  | Armv7-A Apple WatchOS
[`armv7s-apple-ios`](../apple/apple-ios-maintainers-and-requirements.md) | ✓ |  | Armv7-A Apple-A6 Apple iOS
[`armv7a-nuttx-eabi`](../bare-metal-and-consoles/nuttx-elf.md) | ✓ |  | ARMv7-A with NuttX
[`armv7a-nuttx-eabihf`](../bare-metal-and-consoles/nuttx-elf.md) | ✓ |  | ARMv7-A with NuttX, hardfloat
[`thumbv4t-none-eabi`](../bare-metal-and-consoles/arm-none-eabi/armv4t-none-eabi-thumbv4t-none-eabi.md) | * |  | Thumb-mode Bare Armv4T
[`thumbv5te-none-eabi`](../bare-metal-and-consoles/arm-none-eabi/armv5te-none-eabi.md) | * |  | Thumb-mode Bare Armv5TE
[`thumbv6-none-eabi`](../bare-metal-and-consoles/arm-none-eabi/armv6-none-eabi-and-thumbv6-none-eabi.md) | * | | Thumb-mode Bare Armv6
[`thumbv6m-nuttx-eabi`](../bare-metal-and-consoles/nuttx-elf.md) | ✓ |  | ARMv6M with NuttX
[`thumbv7a-nuttx-eabi`](../bare-metal-and-consoles/nuttx-elf.md) | ✓ |  | ARMv7-A with NuttX
[`thumbv7a-nuttx-eabihf`](../bare-metal-and-consoles/nuttx-elf.md) | ✓ |  | ARMv7-A with NuttX, hardfloat
`thumbv7a-pc-windows-msvc` |  |  |
[`thumbv7a-uwp-windows-msvc`](../windows-and-uefi/uwp-windows-msvc.md) |  |  |
[`thumbv7a-vex-v5`](../bare-metal-and-consoles/thumbv7a-vex-v5/maintainers-and-requirements.md) | ✓ |  | Armv7-A Cortex-A9 VEX V5 Brain, VEXos
[`thumbv7em-nuttx-eabi`](../bare-metal-and-consoles/nuttx-elf.md) | ✓ |  | ARMv7EM with NuttX
[`thumbv7em-nuttx-eabihf`](../bare-metal-and-consoles/nuttx-elf.md) | ✓ |  | ARMv7EM with NuttX, hardfloat
[`thumbv7m-nuttx-eabi`](../bare-metal-and-consoles/nuttx-elf.md) | ✓ |  | ARMv7M with NuttX
`thumbv7neon-unknown-linux-musleabihf` | ? |  | Thumb2-mode Armv7-A Linux with NEON, musl 1.2.5
[`thumbv8m.base-nuttx-eabi`](../bare-metal-and-consoles/nuttx-elf.md) | ✓ |  | ARMv8M Baseline with NuttX
[`thumbv8m.main-nuttx-eabi`](../bare-metal-and-consoles/nuttx-elf.md) | ✓ |  | ARMv8M Mainline with NuttX
[`thumbv8m.main-nuttx-eabihf`](../bare-metal-and-consoles/nuttx-elf.md) | ✓ |  | ARMv8M Mainline with NuttX, hardfloat

Source: [`platform-support`](https://doc.rust-lang.org/1.100.1/rustc/platform-support.html#tier-3).
