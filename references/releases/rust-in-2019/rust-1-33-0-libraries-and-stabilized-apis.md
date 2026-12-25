# Rust 1.33.0 (2019-02-28): Libraries and Stabilized APIs

## Libraries

- [The methods `overflowing_{add, sub, mul, shl, shr}` are now `const`
  functions for all numeric types.](https://github.com/rust-lang/rust/pull/57566/)
- [The methods `rotate_left`, `rotate_right`, and `wrapping_{add, sub, mul, shl, shr}`
  are now `const` functions for all numeric types.](https://github.com/rust-lang/rust/pull/57105)
- [The methods `is_positive` and `is_negative` are now `const` functions for
  all signed numeric types.](https://github.com/rust-lang/rust/pull/57105)
- [The `get` method for all `NonZero` types is now `const`.](https://github.com/rust-lang/rust/pull/57167/)
- [The methods `count_ones`, `count_zeros`, `leading_zeros`, `trailing_zeros`,
  `swap_bytes`, `from_be`, `from_le`, `to_be`, `to_le` are now `const` for all
  numeric types.](https://github.com/rust-lang/rust/pull/57234/)
- [`Ipv4Addr::new` is now a `const` function](https://github.com/rust-lang/rust/pull/57234/)

## Stabilized APIs

- [`unix::FileExt::read_exact_at`](../../std/os/unix/fs/file-ext-trait/read-exact-at-and-read-buf-exact-at.md#read_exact_at)
- [`unix::FileExt::write_all_at`](../../std/os/unix/fs/file-ext-trait/write-all-at.md)
- [`Option::transpose`](../../core/option/option-enum/transpose.md)
- [`Result::transpose`](../../core/result/result-enum/transpose.md)
- [`convert::identity`](../../core/convert/identity-function.md)
- [`pin::Pin`](../../core/pin/pin-struct/pin-struct.md)
- [`marker::Unpin`](../../core/marker/unpin-trait.md)
- [`marker::PhantomPinned`](../../core/marker/phantom-pinned-struct.md)
- [`Vec::resize_with`](../../alloc/vec/vec-struct/adding-elements/resize-and-resize-with.md#resize_with)
- [`VecDeque::resize_with`](../../alloc/collections/vec-deque/vec-deque-struct/adding-elements/resize-and-resize-with.md#resize_with)
- [`Duration::as_millis`](../../core/duration-struct/whole-seconds-millis-micros-and-nanos.md#as_millis)
- [`Duration::as_micros`](../../core/duration-struct/whole-seconds-millis-micros-and-nanos.md#as_micros)
- [`Duration::as_nanos`](../../core/duration-struct/whole-seconds-millis-micros-and-nanos.md#as_nanos)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
