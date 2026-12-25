# `i686-unknown-hurd-gnu` and `x86_64-unknown-hurd-gnu`

**Tier: 3**

[GNU/Hurd] is the GNU Hurd is the GNU project's replacement for the Unix kernel.

## Target maintainers

[@sthibaul](https://github.com/sthibaul)

## Requirements

The target supports host tools.

The GNU/Hurd target supports `std` and uses the standard ELF file format.

## Building the target

This target can be built by adding `i686-unknown-hurd-gnu` and
`x86_64-unknown-hurd-gnu` as targets in the rustc list.

## Building Rust programs

[No pre-compiled artifacts: build Rust with the target enabled, or `core` with `build-std`](../apple/x86-64h-apple-darwin.md#building-rust-programs).

## Testing

Tests can be run in the same way as a regular binary.

## Cross-compilation toolchains and C code

The target supports C code, the GNU toolchain calls the target
`i686-unknown-gnu` and `x86_64-unknown-gnu`.

Source: [`hurd`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/hurd.html).
