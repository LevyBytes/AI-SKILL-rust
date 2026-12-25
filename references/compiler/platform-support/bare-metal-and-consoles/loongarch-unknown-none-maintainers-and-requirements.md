# `loongarch*-unknown-none*`: maintainers and requirements

## `loongarch*-unknown-none*`

Freestanding/bare-metal LoongArch binaries in ELF format: firmware, kernels, etc.

| Target | Description | Tier |
|--------|-------------|------|
| `loongarch32-unknown-none` | LoongArch 32-bit, ILP32D ABI (freestanding, hard-float) | Tier 2 |
| `loongarch32-unknown-none-softfloat` | LoongArch 32-bit, ILP32S ABI (freestanding, soft-float) | Tier 2 |
| `loongarch64-unknown-none` | LoongArch 64-bit, LP64D ABI (freestanding, hard-float) | Tier 2 |
| `loongarch64-unknown-none-softfloat` | LoongArch 64-bit, LP64S ABI (freestanding, soft-float) | Tier 2 |

## Target maintainers

[@heiher](https://github.com/heiher)
[@xen0n](https://github.com/xen0n)

## Requirements

[Cross-compiled target without `std`; `alloc` needs an allocator of your own](../linux/mips64-openwrt-linux-musl.md#requirements).

The `*-softfloat` target does not assume existence of FPU or any other LoongArch
ISA extension, and does not make use of any non-GPR register.
This allows the generated code to run in environments, such as kernels, which
may need to avoid the use of such registers or which may have special considerations
about the use of such registers (e.g. saving and restoring them to avoid breaking
userspace code using the same registers). You can change code generation to use
additional CPU features via the `-C target-feature=` codegen options to rustc, or
via the `#[target_feature]` mechanism within Rust code.

By default, code generated with the soft-float target should run on any
LoongArch hardware, with the hard-float target additionally requiring an FPU;
enabling additional target features may raise this baseline.

Code generated with the targets will use the `medium` code model by default.
You can change this using the `-C code-model=` option to rustc.

On `loongarch*-unknown-none*`, `extern "C"` uses the [architecture's standard calling convention](https://github.com/loongson/la-abi-specs/blob/release/lapcs.adoc).

The targets generate binaries in the ELF format. Any alternate formats or
special considerations for binary layout will require linker options or linker
scripts.

Source: [`loongarch-none`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/loongarch-none.html).
