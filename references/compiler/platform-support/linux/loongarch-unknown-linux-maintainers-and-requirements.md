# `loongarch*-unknown-linux-*`: maintainers and requirements

## `loongarch*-unknown-linux-*`

**Tier: 2 (with Host Tools)**

[LoongArch](https://loongson.github.io/LoongArch-Documentation/README-EN.html) Linux targets.
LoongArch is a RISC ISA developed by Loongson Technology Corporation Limited.

| Target | Description |
|--------|-------------|
| `loongarch64-unknown-linux-gnu` | LoongArch64 Linux, LP64D ABI (kernel 5.19, glibc 2.36), LSX required |
| `loongarch64-unknown-linux-musl` | LoongArch64 Linux, LP64D ABI (kernel 5.19, musl 1.2.5), LSX required |

These support both native and cross builds, and have full support for `std`.

Reference material:

* [LoongArch ISA manuals](https://loongson.github.io/LoongArch-Documentation/README-EN.html)
* [Application Binary Interface for the LoongArch&trade; Architecture](https://github.com/loongson/la-abi-specs)

## Target maintainers

[@heiher](https://github.com/heiher)
[@xen0n](https://github.com/xen0n)

## Requirements

### OS Version

The minimum supported Linux version is 5.19.

Some Linux distributions, mostly commercial ones, may provide forked Linux
kernels that has a version number less than 5.19 for their LoongArch ports.
Such kernels may still get patched to be compatible with the upstream Linux
5.19 UAPI, therefore supporting the targets described in this document, but
this is not always the case. The `rustup` installer contains a check for this,
and will abort if incompatibility is detected.

### Host toolchain

The targets require a reasonably up-to-date LoongArch toolchain on the host.
Currently the following components are used by the Rust CI to build the target,
and the versions can be seen as the minimum requirement:

* GNU Binutils 2.45
* GCC 15.x
* glibc 2.36
* linux-headers 5.19

Of these, glibc and linux-headers are at their respective earliest versions with
mainline LoongArch support, so it is impossible to use older versions of these.
Older versions of Binutils and GCC will not work either, due to lack of support
for newer LoongArch ELF relocation types, among other features.

Recent LLVM/Clang toolchains may be able to build the targets, but are not
currently being actively tested.

### CPU features

These targets require the double-precision floating-point and LSX (LoongArch
SIMD Extension) features.

Source: [`loongarch-linux`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/loongarch-linux.html).
