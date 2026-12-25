# Rust 1.43.0 (2020-04-23): Libraries and Stabilized APIs

## Libraries

- [`Arc<[T; N]>`, `Box<[T; N]>`, and `Rc<[T; N]>`, now implement
  `TryFrom<Arc<[T]>>`,`TryFrom<Box<[T]>>`, and `TryFrom<Rc<[T]>>`
  respectively.](https://github.com/rust-lang/rust/pull/69538/) **Note** These conversions are only available when `N`
  is `0..=32`.
- [You can now use associated constants on floats and integers directly, rather
  than having to import the module.](https://github.com/rust-lang/rust/pull/68952/) e.g. You can now write `u32::MAX` or
  `f32::NAN` with no imports.
- [`u8::is_ascii` is now `const`.](https://github.com/rust-lang/rust/pull/68984/)
- [`String` now implements `AsMut<str>`.](https://github.com/rust-lang/rust/pull/68742/)
- [Added the `primitive` module to `std` and `core`.](https://github.com/rust-lang/rust/pull/67637/) This module
  reexports Rust's primitive types. This is mainly useful in macros
  where you want avoid these types being shadowed.
- [Relaxed some of the trait bounds on `HashMap` and `HashSet`.](https://github.com/rust-lang/rust/pull/67642/)
- [`string::FromUtf8Error` now implements `Clone + Eq`.](https://github.com/rust-lang/rust/pull/68738/)

## Stabilized APIs

- [`Once::is_completed`](../../std/sync/once-struct/is-completed.md)
- [`f32::LOG10_2`](../../core/f32/consts/e-and-logarithms-of-two-ten-and-e.md)
- [`f32::LOG2_10`](../../core/f32/consts/e-and-logarithms-of-two-ten-and-e.md)
- [`f64::LOG10_2`](../../core/f64/consts/e-and-logarithms-of-two-ten-and-e.md)
- [`f64::LOG2_10`](../../core/f64/consts/e-and-logarithms-of-two-ten-and-e.md)
- [`iter::once_with`](../../core/iter/sources/once-with-function-and-struct.md)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
