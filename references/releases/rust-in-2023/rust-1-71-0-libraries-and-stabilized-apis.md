# Rust 1.71.0 (2023-07-13): Libraries and Stabilized APIs

## Libraries

- [Rework handling of recursive panics.](https://github.com/rust-lang/rust/pull/110975/)
  Additional panics are allowed while unwinding, as long as they are caught before escaping
  a `Drop` implementation, but panicking within a panic hook is now an immediate abort.
- [Loosen `From<&[T]> for Box<[T]>` bound to `T: Clone`.](https://github.com/rust-lang/rust/pull/103406/)
- [Remove unnecessary `T: Send` bound](https://github.com/rust-lang/rust/pull/111134/)
  in `Error for mpsc::SendError<T>` and `TrySendError<T>`.
- [Fix docs for `alloc::realloc`](https://github.com/rust-lang/rust/pull/108630/)
  to match `Layout` requirements that the size must not exceed `isize::MAX`.
- [Document `const {}` syntax for `std::thread_local`.](https://github.com/rust-lang/rust/pull/110620/)
  This syntax was stabilized in Rust 1.59, but not previously mentioned in release notes.

## Stabilized APIs

- [`CStr::is_empty`](../../core/ffi/cstr-struct/count-bytes-and-is-empty.md#is_empty)
- [`BuildHasher::hash_one`](../../core/hash/build-hasher-trait/hash-one.md)
- [`NonZeroI*::is_positive`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroI32.html#method.is_positive)
- [`NonZeroI*::is_negative`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroI32.html#method.is_negative)
- [`NonZeroI*::checked_neg`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroI32.html#method.checked_neg)
- [`NonZeroI*::overflowing_neg`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroI32.html#method.overflowing_neg)
- [`NonZeroI*::saturating_neg`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroI32.html#method.saturating_neg)
- [`NonZeroI*::wrapping_neg`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroI32.html#method.wrapping_neg)
- [`Neg for NonZeroI*`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroI32.html#impl-Neg-for-NonZeroI32)
- [`Neg for &NonZeroI*`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroI32.html#impl-Neg-for-%26NonZeroI32)
- [`From<[T; N]> for (T...)`](../../core/primitive-types/array-type/array-type.md)
  (array to N-tuple for N in 1..=12)
- [`From<(T...)> for [T; N]`](../../core/primitive-types/array-type/array-type.md)
  (N-tuple to array for N in 1..=12)
- [`windows::io::AsHandle for Box<T>`](../../std/os/windows/io/as-handle-trait.md)
- [`windows::io::AsHandle for Rc<T>`](../../std/os/windows/io/as-handle-trait.md)
- [`windows::io::AsHandle for Arc<T>`](../../std/os/windows/io/as-handle-trait.md)
- [`windows::io::AsSocket for Box<T>`](../../std/os/windows/io/as-socket-trait.md)
- [`windows::io::AsSocket for Rc<T>`](../../std/os/windows/io/as-socket-trait.md)
- [`windows::io::AsSocket for Arc<T>`](../../std/os/windows/io/as-socket-trait.md)

These APIs are now stable in const contexts:

- [`<*const T>::read`](../../core/primitive-types/pointer-type/reading-and-writing/read-and-read-unaligned.md)
- [`<*const T>::read_unaligned`](../../core/primitive-types/pointer-type/reading-and-writing/read-and-read-unaligned.md)
- [`<*mut T>::read`](../../core/primitive-types/pointer-type/reading-and-writing/read-and-read-unaligned.md)
- [`<*mut T>::read_unaligned`](../../core/primitive-types/pointer-type/reading-and-writing/read-and-read-unaligned.md)
- [`ptr::read`](../../core/ptr/read-function.md)
- [`ptr::read_unaligned`](../../core/ptr/read-unaligned-function.md)
- [`<[T]>::split_at`](../../core/primitive-types/slice-type/splitting/split-at-and-split-at-mut.md#split_at)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
