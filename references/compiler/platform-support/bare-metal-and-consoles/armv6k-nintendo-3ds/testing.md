# `armv6k-nintendo-3ds`: testing

Binaries built for this target can be run in an emulator (most commonly
[Citra](https://citra-emu.org/)), or sent to a device through
the use of a tool like devkitARM's `3dslink`. They may also simply be copied
to an SD card to be inserted in the device.

The `cargo-3ds` tool mentioned in [Building Rust programs](building.md#building-rust-programs)
supports the use of `3dslink` with `cargo 3ds run`. The default Rust test runner
is not supported, but
[custom test frameworks](../../../../unstable-features/language-features/macros-and-attributes/custom-test-frameworks-feature.md)
can be used with `cargo 3ds test` to run unit tests on a device.

The Rust test suite for `library/std` is not yet supported.

Source: [`armv6k-nintendo-3ds`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/armv6k-nintendo-3ds.html#testing).
