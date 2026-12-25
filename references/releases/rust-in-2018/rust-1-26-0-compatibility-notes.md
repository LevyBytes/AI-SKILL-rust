# Rust 1.26.0 (2018-05-10): Compatibility Notes

- [aliasing a `Fn` trait as `dyn` no longer works.](https://github.com/rust-lang/rust/pull/48481) E.g. the following
  syntax is now invalid.
  ```
  use std::ops::Fn as dyn;
  fn g(_: Box<dyn(std::fmt::Debug)>) {}
  ```
- [The result of dereferences are no longer promoted to `'static`.](https://github.com/rust-lang/rust/pull/47408)
  e.g.
  ```rust
  fn main() {
      const PAIR: &(i32, i32) = &(0, 1);
      let _reversed_pair: &'static _ = &(PAIR.1, PAIR.0); // Doesn't work
  }
  ```
- [Deprecate `AsciiExt` trait in favor of inherent methods.](https://github.com/rust-lang/rust/pull/49109)
- [`".e0"` will now no longer parse as `0.0` and will instead cause
  an error.](https://github.com/rust-lang/rust/pull/48235)
- [Removed hoedown from rustdoc.](https://github.com/rust-lang/rust/pull/48274)
- [Bounds on higher-kinded lifetimes a hard error.](https://github.com/rust-lang/rust/pull/48326)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
