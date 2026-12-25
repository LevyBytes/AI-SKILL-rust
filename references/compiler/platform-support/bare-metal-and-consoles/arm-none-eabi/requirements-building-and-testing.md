# `{arm,thumb}*-none-eabi(hf)?`: Requirements, building, testing and C code

## Requirements

These targets are cross-compiled and use static linking.

[Using the GNU linker instead of `lld`, set in `.cargo/config.toml` as follows](../aarch64-unknown-none-and-softfloat.md#requirements).

```toml
[target.<your-target>]
linker = "arm-none-eabi-ld"
```

The GNU linker can also be used by specifying `arm-none-eabi-gcc` as the
linker. This is needed when using GCC's link time optimization.

[Bring your own linker script with `-Clink-arg=-Tyour_script.ld`](../aarch64-unknown-none-and-softfloat.md#requirements).

For the `arm*` targets, Thumb-mode code generation can be enabled by using `-C target-feature=+thumb-mode`. Using the unstable
`#![feature(arm_target_feature)]`, the attribute `#[target_feature(enable = "thumb-mode")]` can be applied to individual `unsafe` functions to cause those
functions to be compiled to Thumb-mode code.

## Building Rust Programs

For the Tier 3 targets in this family, rust does not ship pre-compiled
artifacts.

Just use the `build-std` nightly cargo feature to build the `core` library. You
can pass this as a command line argument to cargo, or your `.cargo/config.toml`
file might include the following lines:

```toml
[unstable]
build-std = ["core"]
```

Most of `core` should work as expected, with the following notes:

* Floating-point operations are emulated in software unless LLVM is told to
  enable FPU support (either by using an `eabihf` target, specifying a
  `target-cpu` with FPU support, or using a `target-feature` to support for a
  specific kind of FPU)
* Integer division is also emulated in software on some targets, depending on
  the target, `target-cpu` and `target-feature`s.
* Older Arm architectures (e.g. Armv4, Armv5TE and Armv6-M) are limited to basic
  [`load`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicU32.html#method.load) and [`store`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicU32.html#method.store) operations, and not more
  advanced operations like [`fetch_add`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicU32.html#method.fetch_add) or
  [`compare_exchange`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicU32.html#method.compare_exchange).

`alloc` is also supported, as long as you provide your own global allocator.

Rust programs are output as ELF files.

## Testing

This is a cross-compiled target that you will need to emulate during testing.

The exact emulator that you'll need depends on the specific device you want to
run your code on.

## Cross-compilation toolchains and C code

The target supports C code compiled with the `arm-none-eabi` target triple and
a suitable `-march` or `-mcpu` flag.

`gcc` or `clang` can be used, but note that `gcc` uses `-fshort-enums` by
default for `arm-none*` targets, while `clang` does not. `rustc` matches the
`gcc` behavior, i.e., the size of a `#[repr(C)] enum` in Rust can be as little
as 1 byte, rather than 4, as they are on `arm-linux` targets.

Source: [`arm-none-eabi`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/arm-none-eabi.html#requirements).
