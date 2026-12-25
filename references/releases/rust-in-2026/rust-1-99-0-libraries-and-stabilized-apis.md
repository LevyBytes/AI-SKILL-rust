# Rust 1.99.0 (2026-10-01): Libraries and Stabilized APIs

## Libraries

- Iteration on `RangeInclusive` (`a..=b` ranges) is now [optimized better in some circumstances](https://github.com/rust-lang/rust/pull/155114). As a side effect of this, the behavior of `RangeInclusive` values that has already been exhausted (as an iterator) has changed. For example, the return values of `start()` and `end()` on such ranges may return different values, and using such ranges as slice indexes may have different behavior. These behaviors were not guaranteed to be stable, so these changes are considered to not be breaking changes.
- [Relax `transmute_copy` to accept `?Sized` types](https://github.com/rust-lang/rust/pull/155989)
- [Update `transmute_copy` to use a non-unwinding panic](https://github.com/rust-lang/rust/pull/155989)
- [Don't escape U+FF9E and U+FF9F in `escape_debug_ext`](https://github.com/rust-lang/rust/pull/158057)
- [Re-export `core::fmt::NumBuffer` in `alloc` (and `std`)](https://github.com/rust-lang/rust/pull/161430)

## Stabilized APIs

- [`IntoIterator` for `Box<[T; N]>`](../../core/iter/into-iterator-trait.md)
- [`IntoIterator` for `&Box<[T; N]>`](../../core/iter/into-iterator-trait.md)
- [`IntoIterator` for `&mut Box<[T; N]>`](../../core/iter/into-iterator-trait.md)
- [`VecDeque::retain_back`](../../alloc/collections/vec-deque/vec-deque-struct/removing-elements/truncate-retain-back-and-truncate-to-range.md#retain_back)
- [`core::ffi::VaList`](../../core/ffi/va-list-struct/va-list-struct.md)
- [`Box::into_non_null`](../../alloc/boxed/box-struct/raw-pointers/into-non-null.md)
- [`Box::from_non_null`](../../alloc/boxed/box-struct/raw-pointers/from-non-null.md)
- [`Vec::into_parts`](../../alloc/vec/vec-struct/raw-parts/into-raw-parts-and-into-parts.md#into_parts)
- [`Vec::from_parts`](../../alloc/vec/vec-struct/raw-parts/from-parts.md)
- [`core::mem::size_of_val_raw`](../../core/mem/size-of-val-raw-function.md)
- [`core::mem::align_of_val_raw`](../../core/mem/align-of-val-raw-function.md)
- [`core::alloc::Layout::for_value_raw`](../../core/alloc/layout-struct/new-for-value-and-for-value-raw.md#for_value_raw)
- [`String::from_utf8_lossy_owned`](../../alloc/string/string-struct/construction/from-utf8-lossy-and-from-utf8-lossy-owned.md#from_utf8_lossy_owned)
- [`string::FromUtf8Error::into_utf8_lossy`](../../alloc/string/from-utf8-error-struct/into-utf8-lossy.md)
- [`FusedIterator for StepBy<I>`](../../core/iter/adapter-types/step-by-struct.md)
- [`std::fs::set_times`](../../std/fs/set-times-and-set-times-nofollow.md)
- [`std::fs::set_times_nofollow`](../../std/fs/set-times-and-set-times-nofollow.md)
- [`<LocalKey<Cell<T>>>::update`](../../std/thread/local-key-struct/cell-update.md)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
