# Rust 1.28.0 (2018-08-02): Libraries and Stabilized APIs

## Libraries

- [Implemented `Default` for `&mut str`.](https://github.com/rust-lang/rust/pull/51306/)
- [Implemented `From<bool>` for all integer and unsigned number types.](https://github.com/rust-lang/rust/pull/50554/)
- [Implemented `Extend` for `()`.](https://github.com/rust-lang/rust/pull/50234/)
- [The `Debug` implementation of `time::Duration` should now be more easily
  human readable.](https://github.com/rust-lang/rust/pull/50364/) Previously a `Duration` of one second would printed as
  `Duration { secs: 1, nanos: 0 }` and will now be printed as `1s`.
- [Implemented `From<&String>` for `Cow<str>`, `From<&Vec<T>>` for `Cow<[T]>`,
  `From<Cow<CStr>>` for `CString`, `From<CString>, From<CStr>, From<&CString>`
  for `Cow<CStr>`, `From<OsString>, From<OsStr>, From<&OsString>` for
  `Cow<OsStr>`, `From<&PathBuf>` for `Cow<Path>`, and `From<Cow<Path>>`
  for `PathBuf`.](https://github.com/rust-lang/rust/pull/50170/)
- [Implemented `Shl` and `Shr` for `Wrapping<u128>`
  and `Wrapping<i128>`.](https://github.com/rust-lang/rust/pull/50465/)
- [`DirEntry::metadata` now uses `fstatat` instead of `lstat` when
  possible.](https://github.com/rust-lang/rust/pull/51050/) This can provide up to a 40% speed increase.
- [Improved error messages when using `format!`.](https://github.com/rust-lang/rust/pull/50610/)

## Stabilized APIs

- [`Iterator::step_by`](../../core/iter/iterator-trait/adapting/step-by.md)
- [`Path::ancestors`](../../std/path/path-struct/splitting/ancestors.md)
- [`SystemTime::UNIX_EPOCH`](../../std/time/system-time-struct/unix-epoch.md)
- [`alloc::GlobalAlloc`](../../core/alloc/global-alloc-trait/global-alloc-trait.md)
- [`alloc::Layout`](../../core/alloc/layout-struct/layout-struct.md)
- [`alloc::LayoutErr`](https://doc.rust-lang.org/std/alloc/struct.LayoutErr.html)
- [`alloc::System`](../../std/alloc/system-struct.md)
- [`alloc::alloc`](../../alloc/allocation/alloc-function.md)
- [`alloc::alloc_zeroed`](../../alloc/allocation/alloc-zeroed-function.md)
- [`alloc::dealloc`](../../alloc/allocation/dealloc-function.md)
- [`alloc::realloc`](../../alloc/allocation/realloc-function.md)
- [`alloc::handle_alloc_error`](../../alloc/allocation/handle-alloc-error-function.md)
- [`btree_map::Entry::or_default`](../../alloc/collections/btree-map/entry-enum/or-insert-or-insert-with-and-or-default.md#or_default)
- [`fmt::Alignment`](../../core/fmt/alignment-enum.md)
- [`hash_map::Entry::or_default`](../../std/collections/hash-map/entry-enum/or-insert-and-or-default.md#or_default)
- [`iter::repeat_with`](../../core/iter/sources/repeat-with-function-and-struct.md)
- [`num::NonZeroUsize`](https://doc.rust-lang.org/std/num/struct.NonZeroUsize.html)
- [`num::NonZeroU128`](https://doc.rust-lang.org/std/num/struct.NonZeroU128.html)
- [`num::NonZeroU16`](https://doc.rust-lang.org/std/num/struct.NonZeroU16.html)
- [`num::NonZeroU32`](https://doc.rust-lang.org/std/num/struct.NonZeroU32.html)
- [`num::NonZeroU64`](https://doc.rust-lang.org/std/num/struct.NonZeroU64.html)
- [`num::NonZeroU8`](https://doc.rust-lang.org/std/num/struct.NonZeroU8.html)
- [`ops::RangeBounds`](../../core/ops/ranges/range-bounds-trait/range-bounds-trait-with-start-and-end-bound.md)
- [`slice::SliceIndex`](../../core/slice/slice-index-trait-and-output.md)
- [`slice::from_mut`](../../core/slice/from-ref-and-from-mut-functions.md)
- [`slice::from_ref`](../../core/slice/from-ref-and-from-mut-functions.md)
- [`{Any + Send + Sync}::downcast_mut`](../../core/any/any-trait/downcast-mut.md#downcast_mut)
- [`{Any + Send + Sync}::downcast_ref`](../../core/any/any-trait/downcast-ref.md#downcast_ref)
- [`{Any + Send + Sync}::is`](../../core/any/any-trait/is.md#is)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
