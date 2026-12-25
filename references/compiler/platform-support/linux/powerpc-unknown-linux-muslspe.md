# `powerpc-unknown-linux-muslspe`

**Tier: 3**

This target is very similar to already existing ones like `powerpc-unknown-linux-musl` and `powerpc-unknown-linux-gnuspe`.
This one has PowerPC SPE support for musl. Unfortunately, the last supported gcc version with PowerPC SPE is 8.4.0.

See also [platform support documentation of `powerpc-unknown-linux-gnuspe`](powerpc-unknown-linux-gnuspe.md) for information about PowerPC SPE.

## Target maintainers

[@BKPepe](https://github.com/BKPepe)

## Requirements

[Cross-compiled target without `std`; `alloc` needs an allocator of your own](mips64-openwrt-linux-musl.md#requirements).

This target generated binaries in the ELF format.

## Building the target

This target was tested and used within the `OpenWrt` build system for CZ.NIC Turris 1.x routers using Freescale P2020.

## Building Rust programs

[No pre-compiled artifacts: build Rust with the target enabled, or `core` with `build-std`](../apple/x86-64h-apple-darwin.md#building-rust-programs).

## Testing

This is a cross-compiled target and there is no support to run rustc test suite.

Source: [`powerpc-unknown-linux-muslspe`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/powerpc-unknown-linux-muslspe.html).
