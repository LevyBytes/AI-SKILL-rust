# Rust 1.53.0 (2021-06-17): Libraries and Stabilised APIs

## Libraries

- [Abort messages will now forward to `android_set_abort_message` on
  Android platforms when available.](https://github.com/rust-lang/rust/pull/81469)
- [`slice::IterMut<'_, T>` now implements `AsRef<[T]>`](https://github.com/rust-lang/rust/pull/82771)
- [Arrays of any length now implement `IntoIterator`.](https://github.com/rust-lang/rust/pull/84147)
  Currently calling `.into_iter()` as a method on an array will
  return `impl Iterator<Item=&T>`, but this may change in a
  future edition to change `Item` to `T`. Calling `IntoIterator::into_iter`
  directly on arrays will provide `impl Iterator<Item=T>` as expected.
- [`leading_zeros`, and `trailing_zeros` are now available on all
  `NonZero` integer types.](https://github.com/rust-lang/rust/pull/84082)
- [`{f32, f64}::from_str` now parse and print special values
  (`NaN`, `-0`) according to IEEE 754.](https://github.com/rust-lang/rust/pull/78618)
- [You can now index into slices using `(Bound<usize>, Bound<usize>)`.](https://github.com/rust-lang/rust/pull/77704)
- [Add the `BITS` associated constant to all numeric types.](https://github.com/rust-lang/rust/pull/82565)

## Stabilised APIs

- [`AtomicBool::fetch_update`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicBool.html#method.fetch_update)
- [`AtomicPtr::fetch_update`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicPtr.html#method.fetch_update)
- [`BTreeMap::retain`](../../alloc/collections/btree-map/btree-map-struct/retain.md)
- [`BTreeSet::retain`](../../alloc/collections/btree-set/btree-set-struct/retain.md)
- [`BufReader::seek_relative`](../../alloc/io/buf-reader-struct/seek-and-seek-relative.md#seek_relative)
- [`DebugStruct::non_exhaustive`](../../core/fmt/debug-struct-struct/finish-and-finish-non-exhaustive.md#finish_non_exhaustive)
- [`Duration::MAX`](../../core/duration-struct/max.md)
- [`Duration::ZERO`](../../core/duration-struct/zero-and-is-zero.md#zero)
- [`Duration::is_zero`](../../core/duration-struct/zero-and-is-zero.md#is_zero)
- [`Duration::saturating_add`](../../core/duration-struct/checked-add-and-saturating-add.md#saturating_add)
- [`Duration::saturating_mul`](../../core/duration-struct/checked-mul-and-saturating-mul.md#saturating_mul)
- [`Duration::saturating_sub`](../../core/duration-struct/checked-sub-and-saturating-sub.md#saturating_sub)
- [`ErrorKind::Unsupported`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`Option::insert`](../../core/option/option-enum/insert.md)
- [`Ordering::is_eq`](../../core/cmp/ordering-enum/is-eq-and-is-ne.md#is_eq)
- [`Ordering::is_ge`](../../core/cmp/ordering-enum/is-lt-is-le-is-gt-and-is-ge.md#is_ge)
- [`Ordering::is_gt`](../../core/cmp/ordering-enum/is-lt-is-le-is-gt-and-is-ge.md#is_gt)
- [`Ordering::is_le`](../../core/cmp/ordering-enum/is-lt-is-le-is-gt-and-is-ge.md#is_le)
- [`Ordering::is_lt`](../../core/cmp/ordering-enum/is-lt-is-le-is-gt-and-is-ge.md#is_lt)
- [`Ordering::is_ne`](../../core/cmp/ordering-enum/is-eq-and-is-ne.md#is_ne)
- [`OsStr::is_ascii`](../../std/ffi/os-str/os-str-struct/is-ascii.md)
- [`OsStr::make_ascii_lowercase`](../../std/ffi/os-str/os-str-struct/make-ascii-lowercase-and-uppercase.md#make_ascii_lowercase)
- [`OsStr::make_ascii_uppercase`](../../std/ffi/os-str/os-str-struct/make-ascii-lowercase-and-uppercase.md#make_ascii_uppercase)
- [`OsStr::to_ascii_lowercase`](../../std/ffi/os-str/os-str-struct/to-ascii-lowercase-and-uppercase.md#to_ascii_lowercase)
- [`OsStr::to_ascii_uppercase`](../../std/ffi/os-str/os-str-struct/to-ascii-lowercase-and-uppercase.md#to_ascii_uppercase)
- [`Peekable::peek_mut`](../../core/iter/adapter-types/peekable-struct/peek-and-peek-mut.md#peek_mut)
- [`Rc::decrement_strong_count`](../../alloc/rc/rc-struct/raw-pointers/increment-and-decrement-strong-count.md#decrement_strong_count)
- [`Rc::increment_strong_count`](../../alloc/rc/rc-struct/raw-pointers/increment-and-decrement-strong-count.md#increment_strong_count)
- [`Vec::extend_from_within`](../../alloc/vec/vec-struct/adding-elements/extend-from-within.md)
- [`array::from_mut`](../../core/array/from-ref-and-from-mut-functions.md)
- [`array::from_ref`](../../core/array/from-ref-and-from-mut-functions.md)
- [`cmp::max_by_key`](../../core/cmp/max-by-and-max-by-key-functions.md)
- [`cmp::max_by`](../../core/cmp/max-by-and-max-by-key-functions.md)
- [`cmp::min_by_key`](../../core/cmp/min-by-and-min-by-key-functions.md)
- [`cmp::min_by`](../../core/cmp/min-by-and-min-by-key-functions.md)
- [`f32::is_subnormal`](../../core/primitive-types/float-types/is-subnormal-and-is-normal.md#is_subnormal)
- [`f64::is_subnormal`](../../core/primitive-types/float-types/is-subnormal-and-is-normal.md#is_subnormal)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
