# Rust 1.36.0 (2019-07-04)

## Language

- [Non-Lexical Lifetimes are now enabled on the 2015 edition.](https://github.com/rust-lang/rust/pull/59114/)
- [The order of traits in trait objects no longer affects the semantics of that
  object.](https://github.com/rust-lang/rust/pull/59445/) e.g. `dyn Send + fmt::Debug` is now equivalent to
  `dyn fmt::Debug + Send`, where this was previously not the case.

## Libraries

- [`HashMap`'s implementation has been replaced with `hashbrown::HashMap` implementation.](https://github.com/rust-lang/rust/pull/58623/)
- [`TryFromSliceError` now implements `From<Infallible>`.](https://github.com/rust-lang/rust/pull/60318/)
- [`mem::needs_drop` is now available as a const fn.](https://github.com/rust-lang/rust/pull/60364/)
- [`alloc::Layout::from_size_align_unchecked` is now available as a const fn.](https://github.com/rust-lang/rust/pull/60370/)
- [`String` now implements `BorrowMut<str>`.](https://github.com/rust-lang/rust/pull/60404/)
- [`io::Cursor` now implements `Default`.](https://github.com/rust-lang/rust/pull/60234/)
- [Both `NonNull::{dangling, cast}` are now const fns.](https://github.com/rust-lang/rust/pull/60244/)
- [The `alloc` crate is now stable.](https://github.com/rust-lang/rust/pull/59675/) `alloc` allows you to use a subset
  of `std` (e.g. `Vec`, `Box`, `Arc`) in `#![no_std]` environments if the
  environment has access to heap memory allocation.
- [`String` now implements `From<&String>`.](https://github.com/rust-lang/rust/pull/59825/)
- [You can now pass multiple arguments to the `dbg!` macro.](https://github.com/rust-lang/rust/pull/59826/) `dbg!` will
  return a tuple of each argument when there is multiple arguments.
- [`Result::{is_err, is_ok}` are now `#[must_use]` and will produce a warning if
  not used.](https://github.com/rust-lang/rust/pull/59648/)

## Stabilized APIs

- [`VecDeque::rotate_left`](../../alloc/collections/vec-deque/vec-deque-struct/rotate-left-and-rotate-right.md#rotate_left)
- [`VecDeque::rotate_right`](../../alloc/collections/vec-deque/vec-deque-struct/rotate-left-and-rotate-right.md#rotate_right)
- [`Iterator::copied`](../../core/iter/iterator-trait/adapting/copied-and-cloned.md#copied)
- [`io::IoSlice`](../../core/io/io-slice-struct/io-slice-struct.md)
- [`io::IoSliceMut`](../../core/io/io-slice-mut-struct/io-slice-mut-struct.md)
- [`Read::read_vectored`](../../alloc/io/read-trait/read-vectored-and-is-read-vectored.md#read_vectored)
- [`Write::write_vectored`](../../core/io/write-trait/write-vectored-and-is-write-vectored.md#write_vectored)
- [`str::as_mut_ptr`](../../core/primitive-types/str-type/utf8-and-bytes/as-ptr-and-as-mut-ptr.md#as_mut_ptr)
- [`mem::MaybeUninit`](../../core/mem/maybe-uninit-union/maybe-uninit-union.md)
- [`pointer::align_offset`](../../core/primitive-types/pointer-type/address-and-alignment/align-offset-on-const-pointers.md)
- [`future::Future`](../../core/future/future-trait.md)
- [`task::Context`](../../core/task/context-struct.md)
- [`task::RawWaker`](../../core/task/raw-waker-struct.md)
- [`task::RawWakerVTable`](../../core/task/raw-waker-vtable-struct.md)
- [`task::Waker`](../../core/task/waker-struct/waker-struct.md)
- [`task::Poll`](../../core/task/poll-enum/poll-enum.md)

## Cargo

- [Cargo will now produce an error if you attempt to use the name of a required dependency as a feature.](https://github.com/rust-lang/cargo/pull/6860/)
- [You can now pass the `--offline` flag to run cargo without accessing the network.](https://github.com/rust-lang/cargo/pull/6934/)

You can find further change's in [Cargo's 1.36.0 release notes](https://github.com/rust-lang/cargo/blob/master/CHANGELOG.md#cargo-136-2019-07-04).

## Clippy

There have been numerous additions and fixes to clippy, see [Clippy's 1.36.0 release notes](https://github.com/rust-lang/rust-clippy/blob/master/CHANGELOG.md#rust-136) for more details.

## Compatibility Notes

- With the stabilisation of `mem::MaybeUninit`, `mem::uninitialized` use is no
  longer recommended, and will be deprecated in 1.39.0.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
