# Rust 1.51.0 (2021-03-25): Compatibility Notes

- [WASI platforms no longer use the `wasm-bindgen` ABI, and instead use the wasm32 ABI.](https://github.com/rust-lang/rust/pull/79998)
- [`rustc` no longer promotes division, modulo and indexing operations to `const` that
  could fail.](https://github.com/rust-lang/rust/pull/80579)
- [The minimum version of glibc for the following platforms has been bumped to version 2.31
  for the distributed artifacts.](https://github.com/rust-lang/rust/pull/81521)
    - `armv5te-unknown-linux-gnueabi`
    - `sparc64-unknown-linux-gnu`
    - `thumbv7neon-unknown-linux-gnueabihf`
    - `armv7-unknown-linux-gnueabi`
    - `x86_64-unknown-linux-gnux32`
- [`atomic::spin_loop_hint` has been deprecated.](https://github.com/rust-lang/rust/pull/80966) It's recommended to use `hint::spin_loop` instead.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
