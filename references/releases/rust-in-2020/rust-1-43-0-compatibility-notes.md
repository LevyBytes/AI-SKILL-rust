# Rust 1.43.0 (2020-04-23): Compatibility Notes

- [Having trailing syntax in the `assert!` macro is now a hard error.](https://github.com/rust-lang/rust/pull/69548/) This
  has been a warning since 1.36.0.
- [Fixed `Self` not having the correctly inferred type.](https://github.com/rust-lang/rust/pull/69340) This incorrectly
  led to some instances being accepted, and now correctly emits a hard error.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
