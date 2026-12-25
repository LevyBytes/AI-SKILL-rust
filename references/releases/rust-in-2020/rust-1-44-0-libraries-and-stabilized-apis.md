# Rust 1.44.0 (2020-06-04): Libraries and Stabilized APIs

## Libraries

- [Special cased `vec![]` to map directly to `Vec::new()`.](https://github.com/rust-lang/rust/pull/70632/) This allows
  `vec![]` to be able to be used in `const` contexts.
- [`convert::Infallible` now implements `Hash`.](https://github.com/rust-lang/rust/pull/70281/)
- [`OsString` now implements `DerefMut` and `IndexMut` returning
  a `&mut OsStr`.](https://github.com/rust-lang/rust/pull/70048/)
- [Unicode 13 is now supported.](https://github.com/rust-lang/rust/pull/69929/)
- [`String` now implements `From<&mut str>`.](https://github.com/rust-lang/rust/pull/69661/)
- [`IoSlice` now implements `Copy`.](https://github.com/rust-lang/rust/pull/69403/)
- [`Vec<T>` now implements `From<[T; N]>`.](https://github.com/rust-lang/rust/pull/68692/) Where `N` is at most 32.
- [`proc_macro::LexError` now implements `fmt::Display` and `Error`.](https://github.com/rust-lang/rust/pull/68899/)
- [`from_le_bytes`, `to_le_bytes`, `from_be_bytes`, `to_be_bytes`,
  `from_ne_bytes`, and `to_ne_bytes` methods are now `const` for all
  integer types.](https://github.com/rust-lang/rust/pull/69373/)

## Stabilized APIs

- [`PathBuf::with_capacity`](../../std/path/path-buf-struct/new-and-with-capacity.md#with_capacity)
- [`PathBuf::capacity`](../../std/path/path-buf-struct/capacity-reserve-and-shrink.md#capacity)
- [`PathBuf::clear`](../../std/path/path-buf-struct/pop-and-clear.md#clear)
- [`PathBuf::reserve`](../../std/path/path-buf-struct/capacity-reserve-and-shrink.md#reserve)
- [`PathBuf::reserve_exact`](../../std/path/path-buf-struct/capacity-reserve-and-shrink.md#reserve_exact)
- [`PathBuf::shrink_to_fit`](../../std/path/path-buf-struct/capacity-reserve-and-shrink.md#shrink_to_fit)
- [`f32::to_int_unchecked`](../../core/primitive-types/float-types/conversion/to-int-unchecked.md)
- [`f64::to_int_unchecked`](../../core/primitive-types/float-types/conversion/to-int-unchecked.md)
- [`Layout::align_to`](../../core/alloc/layout-struct/align-to-and-adjust-alignment-to.md#align_to)
- [`Layout::pad_to_align`](../../core/alloc/layout-struct/padding-needed-for-and-pad-to-align.md#pad_to_align)
- [`Layout::array`](../../core/alloc/layout-struct/array-repeat-and-repeat-packed.md#array)
- [`Layout::extend`](../../core/alloc/layout-struct/extend-and-extend-packed.md#extend)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
