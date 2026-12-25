# Tier 2 with Host Tools

Tier 2 targets can be thought of as "guaranteed to build". The Rust project
builds official binary releases of the standard library (or, in some cases,
only the `core` library) for each tier 2 target, and automated builds
ensure that each tier 2 target can be used as build target after each change. Automated tests are
not always run so it's not guaranteed to produce a working build, but tier 2
targets often work to quite a good degree and patches are always welcome!

Tier 2 target-specific code is not closely scrutinized by Rust team(s) when
modifications are made. Bugs are possible in all code, but the level of quality
control for these targets is likely to be lower. See [library team
policy](https://std-dev-guide.rust-lang.org/policy/target-code.html) for
details on the review practices for standard library code.

Tier 2 targets with host tools additionally support running tools like `rustc`
and `cargo` natively on the target, and automated builds ensure that the host
tools build as well. This allows the target to be used as a development
platform, not just a compilation target. For the full requirements, see [Tier 2
with Host Tools](../tier-policy/tier-two-with-host-tools.md) in the Target
Tier Policy.

All tier 2 targets with host tools support the full standard library.

**NOTE:** The `rust-docs` component is not usually built for tier 2 targets,
so Rustup may install the documentation for a similar tier 1 target instead.

target | notes
-------|-------
[`aarch64-pc-windows-gnullvm`](../windows-and-uefi/windows-gnullvm.md) | ARM64 MinGW (Windows 10+), LLVM ABI
[`aarch64-unknown-freebsd`](../bsd-and-unix/unknown-freebsd.md) | ARM64 FreeBSD
[`aarch64-unknown-linux-musl`](../linux/aarch64-unknown-linux-musl.md) | ARM64 Linux with musl 1.2.5
[`aarch64-unknown-linux-ohos`](../bsd-and-unix/unknown-linux-ohos/maintainers-and-requirements.md) | ARM64 OpenHarmony
`arm-unknown-linux-gnueabi` | Armv6 Linux (kernel 3.2+, glibc 2.17)
`arm-unknown-linux-gnueabihf` | Armv6 Linux, hardfloat (kernel 3.2+, glibc 2.17)
[`armv7-unknown-linux-gnueabihf`](../linux/arm-linux/armv7-unknown-linux-gnueabi-and-gnueabihf.md) | Armv7-A Linux, hardfloat (kernel 3.2+, glibc 2.17)
[`armv7-unknown-linux-ohos`](../bsd-and-unix/unknown-linux-ohos/maintainers-and-requirements.md) | Armv7-A OpenHarmony
[`loongarch64-unknown-linux-gnu`](../linux/loongarch-unknown-linux-maintainers-and-requirements.md) | LoongArch64 Linux, LP64D ABI (kernel 5.19+, glibc 2.36), LSX required
[`loongarch64-unknown-linux-musl`](../linux/loongarch-unknown-linux-maintainers-and-requirements.md) | LoongArch64 Linux, LP64D ABI (kernel 5.19+, musl 1.2.5), LSX required
`powerpc-unknown-linux-gnu` | PowerPC Linux (kernel 3.2+, glibc 2.17)
`powerpc64-unknown-linux-gnu` | PPC64 Linux (kernel 3.2+, glibc 2.17)
[`powerpc64-unknown-linux-musl`](../linux/powerpc64-unknown-linux-musl.md) | PPC64 Linux (kernel 4.19+, musl 1.2.5)
[`powerpc64le-unknown-linux-gnu`](../linux/powerpc64le-unknown-linux-gnu.md) | PPC64LE Linux (kernel 3.10+, glibc 2.17)
[`powerpc64le-unknown-linux-musl`](../linux/powerpc64le-unknown-linux-musl.md) | PPC64LE Linux (kernel 4.19+, musl 1.2.5)
[`riscv64gc-unknown-linux-gnu`](../linux/riscv64gc-unknown-linux-gnu/maintainers-and-requirements.md) | RISC-V Linux (kernel 4.20+, glibc 2.29)
[`riscv64gc-unknown-linux-musl`](../linux/riscv64gc-unknown-linux-musl.md) | RISC-V Linux (kernel 4.20+, musl 1.2.5)
[`s390x-unknown-linux-gnu`](../linux/s390x-unknown-linux-gnu/maintainers-and-requirements.md) | S390x Linux (kernel 3.2+, glibc 2.17)
[`x86_64-apple-darwin`](../apple/apple-darwin.md) | 64-bit macOS (10.12+, Sierra+)
[`x86_64-pc-windows-gnullvm`](../windows-and-uefi/windows-gnullvm.md) | 64-bit x86 MinGW (Windows 10+), LLVM ABI
[`x86_64-unknown-freebsd`](../bsd-and-unix/unknown-freebsd.md) | 64-bit x86 FreeBSD
[`x86_64-unknown-illumos`](../bsd-and-unix/aarch64-and-x86-64-unknown-illumos.md) | illumos
`x86_64-unknown-linux-musl` | 64-bit Linux with musl 1.2.5
[`x86_64-unknown-linux-ohos`](../bsd-and-unix/unknown-linux-ohos/maintainers-and-requirements.md) | x86_64 OpenHarmony
[`x86_64-unknown-netbsd`](../bsd-and-unix/unknown-netbsd-maintainers-and-requirements.md) | NetBSD/amd64
[`x86_64-pc-solaris`](../bsd-and-unix/sparcv9-sun-solaris-and-x86-64-pc-solaris.md) | 64-bit x86 Solaris 11.4
[`sparcv9-sun-solaris`](../bsd-and-unix/sparcv9-sun-solaris-and-x86-64-pc-solaris.md) | SPARC V9 Solaris 11.4

Source: [`platform-support`](https://doc.rust-lang.org/1.100.1/rustc/platform-support.html#tier-2-with-host-tools).
