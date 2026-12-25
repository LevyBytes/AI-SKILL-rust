# Tier 3 RISC-V and MIPS targets

target | std | host | notes
-------|:---:|:----:|-------
`mips-unknown-linux-gnu` | ✓ | ✓ | MIPS Linux (kernel 4.4, glibc 2.23) [^snan-inverted]
`mips-unknown-linux-musl` | ✓ |  | MIPS Linux with musl 1.2.5 [^snan-inverted]
`mips-unknown-linux-uclibc` | ✓ |  | MIPS Linux with uClibc [^snan-inverted]
[`mips64-openwrt-linux-musl`](../linux/mips64-openwrt-linux-musl.md) | ? |  | MIPS64 for OpenWrt Linux musl 1.2.5 [^snan-inverted]
`mips64-unknown-linux-gnuabi64` | ✓ | ✓ | MIPS64 Linux, N64 ABI (kernel 4.4, glibc 2.23) [^snan-inverted]
[`mips64-unknown-linux-muslabi64`](../linux/mips64-unknown-linux-muslabi64.md) | ✓ | ✓ | MIPS64 Linux, N64 ABI, musl 1.2.5 [^snan-inverted]
`mips64el-unknown-linux-gnuabi64` | ✓ | ✓ | MIPS64 (little endian) Linux, N64 ABI (kernel 4.4, glibc 2.23) [^snan-inverted]
`mips64el-unknown-linux-muslabi64` | ✓ |  | MIPS64 (little endian) Linux, N64 ABI, musl 1.2.5 [^snan-inverted]
`mipsel-sony-psp` | * |  | MIPS (LE) Sony PlayStation Portable (PSP) [^snan-inverted]
[`mipsel-sony-psx`](../bare-metal-and-consoles/mipsel-sony-psx.md) | * |  | MIPS (LE) Sony PlayStation 1 (PSX) [^snan-inverted]
[`mipsel-unknown-linux-gnu`](../linux/mipsel-unknown-linux-gnu.md) | ✓ | ✓ | MIPS (little endian) Linux (kernel 4.4, glibc 2.23) [^snan-inverted]
`mipsel-unknown-linux-musl` | ✓ |  | MIPS (little endian) Linux with musl 1.2.5 [^snan-inverted]
`mipsel-unknown-linux-uclibc` | ✓ |  | MIPS (LE) Linux with uClibc [^snan-inverted]
[`mipsel-unknown-netbsd`](../bsd-and-unix/unknown-netbsd-maintainers-and-requirements.md) | ✓ | ✓ | 32-bit MIPS (LE), requires mips32 cpu support [^snan-inverted]
`mipsel-unknown-none` | * |  | Bare MIPS (LE) softfloat [^snan-inverted]
[`mips-mti-none-elf`](../bare-metal-and-consoles/mips-mti-none-elf.md) | * |  | Bare MIPS32r2 (BE) softfloat [^snan-inverted]
[`mipsel-mti-none-elf`](../bare-metal-and-consoles/mips-mti-none-elf.md) | * |  | Bare MIPS32r2 (LE) softfloat [^snan-inverted]
[`mipsisa32r6-unknown-linux-gnu`](../linux/mipsisa-r6-unknown-linux-gnu/maintainers-and-requirements.md) | ? |  | 32-bit MIPS Release 6 Big Endian
[`mipsisa32r6el-unknown-linux-gnu`](../linux/mipsisa-r6-unknown-linux-gnu/maintainers-and-requirements.md) | ? |  | 32-bit MIPS Release 6 Little Endian
[`mipsisa64r6-unknown-linux-gnuabi64`](../linux/mipsisa-r6-unknown-linux-gnu/maintainers-and-requirements.md) | ? |  | 64-bit MIPS Release 6 Big Endian
[`mipsisa64r6el-unknown-linux-gnuabi64`](../linux/mipsisa-r6-unknown-linux-gnu/maintainers-and-requirements.md) | ✓ | ✓ | 64-bit MIPS Release 6 Little Endian
[`riscv32-wrs-vxworks`](../bsd-and-unix/wrs-vxworks.md) | ✓ |  |
[`riscv32e-unknown-none-elf`](../bare-metal-and-consoles/riscv32e-em-emc-unknown-none-elf.md) | * |  | Bare RISC-V (RV32E ISA)
[`riscv32em-unknown-none-elf`](../bare-metal-and-consoles/riscv32e-em-emc-unknown-none-elf.md) | * |  | Bare RISC-V (RV32EM ISA)
[`riscv32emc-unknown-none-elf`](../bare-metal-and-consoles/riscv32e-em-emc-unknown-none-elf.md) | * |  | Bare RISC-V (RV32EMC ISA)
`riscv32gc-unknown-linux-gnu` | ✓ |  | RISC-V Linux (kernel 5.4, glibc 2.33)
`riscv32gc-unknown-linux-musl` | ? |  | RISC-V Linux (kernel 5.4, musl 1.2.5)
[`riscv32im-risc0-zkvm-elf`](../bare-metal-and-consoles/riscv32im-risc0-zkvm-elf.md) | ? |  | RISC Zero's zero-knowledge Virtual Machine (RV32IM ISA)
[`riscv32ima-unknown-none-elf`](../bare-metal-and-consoles/riscv32i-im-ima-imc-imfc-imac-imafc-unknown-none-elf.md) | * |  | Bare RISC-V (RV32IMA ISA)
[`riscv32imfc-unknown-none-elf`](../bare-metal-and-consoles/riscv32i-im-ima-imc-imfc-imac-imafc-unknown-none-elf.md) | * |  | Bare RISC-V (RV32IMFC ISA, hardware single-float, no atomics)
[`riscv32imac-esp-espidf`](../bare-metal-and-consoles/espidf.md) | ✓ |  | RISC-V ESP-IDF
[`riscv32imac-unknown-nuttx-elf`](../bare-metal-and-consoles/nuttx-elf.md) | ✓ |  | RISC-V 32bit with NuttX
[`riscv32imac-unknown-xous-elf`](../bare-metal-and-consoles/riscv32imac-unknown-xous-elf.md) | ? |  | RISC-V Xous (RV32IMAC ISA)
[`riscv32imafc-esp-espidf`](../bare-metal-and-consoles/espidf.md) | ✓ |  | RISC-V ESP-IDF
[`riscv32imafc-unknown-nuttx-elf`](../bare-metal-and-consoles/nuttx-elf.md) | ✓ |  | RISC-V 32bit with NuttX
[`riscv32imc-esp-espidf`](../bare-metal-and-consoles/espidf.md) | ✓ |  | RISC-V ESP-IDF
[`riscv32imc-unknown-nuttx-elf`](../bare-metal-and-consoles/nuttx-elf.md) | ✓ |  | RISC-V 32bit with NuttX
[`riscv64-linux-android`](../bsd-and-unix/linux-android-and-linux-androideabi.md) | ? |  | RISC-V 64-bit Android
[`riscv64-oe-linux-gnu`](../linux/oe-linux-gnu.md) | ✓ |  | RISC-V OpenEmbedded/Yocto Linux (GNU)
[`riscv64-wrs-vxworks`](../bsd-and-unix/wrs-vxworks.md) | ✓ |  |
`riscv64gc-unknown-freebsd` | ? |  | RISC-V FreeBSD
[`riscv64gc-unknown-fuchsia`](../bsd-and-unix/fuchsia/maintainers-and-requirements.md) | ✓ |  | RISC-V Fuchsia
[`riscv64gc-unknown-hermit`](../bsd-and-unix/unknown-hermit.md) | ✓ |  | RISC-V Hermit
[`riscv64gc-unknown-managarm-mlibc`](../bsd-and-unix/unknown-managarm-mlibc.md) | ? |  | RISC-V Managarm
[`riscv64gc-unknown-netbsd`](../bsd-and-unix/unknown-netbsd-maintainers-and-requirements.md) | ✓ | ✓ | RISC-V NetBSD
[`riscv64gc-unknown-nuttx-elf`](../bare-metal-and-consoles/nuttx-elf.md) | ✓ |  | RISC-V 64bit with NuttX
[`riscv64gc-unknown-openbsd`](../bsd-and-unix/unknown-openbsd.md) | ✓ | ✓ | OpenBSD/riscv64
[`riscv64gc-unknown-redox`](../bsd-and-unix/unknown-redox.md) | ✓ |  | RISC-V 64bit Redox OS
[`riscv64im-unknown-none-elf`](../bare-metal-and-consoles/riscv64im-unknown-none-elf.md) | * |  | Bare RISC-V (RV64IM ISA)
[`riscv64imac-unknown-nuttx-elf`](../bare-metal-and-consoles/nuttx-elf.md) | ✓ |  | RISC-V 64bit with NuttX

[^snan-inverted]: On these targets, the treatment of floating-point NaN values is non-compliant. The bit representation for signaling NaNs is inverted compared to [what Rust expects](../../../core/primitive-types/float-types/f32-type.md). This means that operations that are expected to return a quiet NaN may return a signaling NaN. See [issue #68925](https://github.com/rust-lang/rust/issues/68925).

Source: [`platform-support`](https://doc.rust-lang.org/1.100.1/rustc/platform-support.html#tier-3).
