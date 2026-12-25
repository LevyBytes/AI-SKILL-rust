# Rust 1.27.0 (2018-06-21): Compatibility Notes

- [Calling a `CharExt` or `StrExt` method directly on core will no longer
  work.](https://github.com/rust-lang/rust/pull/49896/) e.g. `::core::prelude::v1::StrExt::is_empty("")` will not
  compile, `"".is_empty()` will still compile.
- [`Debug` output on `atomic::{AtomicBool, AtomicIsize, AtomicPtr, AtomicUsize}`
  will only print the inner type.](https://github.com/rust-lang/rust/pull/48553/) E.g.
  `print!("{:?}", AtomicBool::new(true))` will print `true`,
  not `AtomicBool(true)`.
- [The maximum number for `repr(align(N))` is now 2²⁹.](https://github.com/rust-lang/rust/pull/50378/) Previously you
  could enter higher numbers but they were not supported by LLVM. Up to 512MB
  alignment should cover all use cases.
- The `.description()` method on the `std::error::Error` trait
  [has been soft-deprecated](https://github.com/rust-lang/rust/pull/50163). It is no longer required to implement it.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
