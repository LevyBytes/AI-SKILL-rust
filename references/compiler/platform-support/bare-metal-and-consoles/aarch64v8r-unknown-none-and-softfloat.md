# `aarch64v8r-unknown-none` and `aarch64v8r-unknown-none-softfloat`

* **Tier: 3**
* **Library Support:** core and alloc (bare-metal, `#![no_std]`)

Bare-metal target for CPUs in the Armv8-R architecture family, running in
AArch64 mode. Processors in this family include the
[Arm Cortex-R82](https://developer.arm.com/processors/Cortex-R82).

For Armv8-R CPUs running in AArch32 mode (such as the Arm Cortex-R52), see
[`armv8r-none-eabihf`](arm-none-eabi/armv8r-none-eabihf-and-thumbv8r-none-eabihf.md) instead.

## Target maintainers

- [Rust Embedded Devices Working Group Arm Team](https://github.com/rust-embedded/wg?tab=readme-ov-file#the-arm-team)
- [arm-maintainers](https://github.com/rust-lang/team/blob/master/teams/arm-maintainers.toml) ([rust@arm.com](mailto:rust@arm.com))
    - Use `@rustbot ping arm-maintainers` to ping us

## Target CPU and Target Feature options

Unlike AArch64 v8-A processors, not all AArch64 v8-R processors include an FPU
(that is, not all Armv8-R AArch64 processors implement the optional Armv8
`FEAT_FP` extension). If you do not have an FPU, or have an FPU but wish to use
a soft-float ABI anyway, you should use the `aarch64v8r-unknown-none-softfloat`
target. If you wish to use the standard hard-float Arm AArch64 calling
convention, and you have an FPU, you can use the `aarch64v8r-unknown-none`
target.

When using the `aarch64v8r-unknown-none` target, the minimum floating-point
features assumed are the Advanced SIMD features (`FEAT_AdvSIMD`, or `+neon`),
the implementation of which is branded Arm NEON.

If your processor supports a different set of floating-point features than the
default expectations then these should also be enabled or disabled as needed
with [`-C target-feature=(+/-)`](../../command-line-arguments/codegen-options/target-cpu-tune-cpu-and-target-feature.md#target-feature). However, note that currently
Rust does not support building hard-float AArch64 targets with Advanced SIMD
support disabled. It is also possible to tell Rust (or LLVM) that you have a
specific model of Arm processor, using the [`-Ctarget-cpu`](../../command-line-arguments/codegen-options/target-cpu-tune-cpu-and-target-feature.md#target-cpu) option.
Doing so may change the default set of target-features enabled.

## Requirements

These targets are cross-compiled and use static linking.

[Using the GNU linker instead of `lld`, set in `.cargo/config.toml` as follows](aarch64-unknown-none-and-softfloat.md#requirements).

```toml
[target.aarch64-unknown-none]
linker = "aarch64-none-elf-ld"
```

The GNU linker can also be used by specifying `aarch64-none-elf-gcc` as the
linker. This is needed when using GCC's link time optimization.

[Bring your own linker script with `-Clink-arg=-Tyour_script.ld`](aarch64-unknown-none-and-softfloat.md#requirements).

## Cross-compilation toolchains and C code

This target supports C code compiled with the `aarch64-none-elf` target
triple and a suitable `-march` or `-mcpu` flag.

## Start-up and Low-Level Code

The [Rust Embedded Devices Working Group Arm Team](https://github.com/rust-embedded/wg?tab=readme-ov-file#the-arm-team) maintain the
[`aarch64-cpu`](https://docs.rs/aarch64-cpu) crate, which may be useful for writing bare-metal code using
this target.

Source: [`aarch64v8r-unknown-none`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/aarch64v8r-unknown-none.html).
