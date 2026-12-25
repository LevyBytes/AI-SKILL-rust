# Rust 1.85.0 (2025-02-20): Libraries and Stabilized APIs

## Libraries

- [Panics in the standard library now have a leading `library/` in their path](https://github.com/rust-lang/rust/pull/132390)
- [`std::env::home_dir()` on Windows now ignores the non-standard `$HOME` environment variable](https://github.com/rust-lang/rust/pull/132515)

  It will be un-deprecated in a subsequent release.
- [Add `AsyncFn*` to the prelude in all editions.](https://github.com/rust-lang/rust/pull/132611)

## Stabilized APIs

- [`BuildHasherDefault::new`](../../core/hash/build-hasher-default-struct.md#new)
- [`ptr::fn_addr_eq`](../../core/ptr/fn-addr-eq-function.md)
- [`io::ErrorKind::QuotaExceeded`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`io::ErrorKind::CrossesDevices`](../../core/io/error-kind-enum/error-kind-enum.md)
- [`{float}::midpoint`](../../core/primitive-types/float-types/midpoint.md)
- [Unsigned `{integer}::midpoint`](../../core/primitive-types/integer-types/arithmetic/midpoint.md)
- [`NonZeroU*::midpoint`](../../core/num/non-zero-u32-alias.md)
- [impl `std::iter::Extend` for tuples with arity 1 through 12](../../core/iter/extend-trait.md)
- [`FromIterator<(A, ...)>` for tuples with arity 1 through 12](../../core/iter/from-iterator-trait.md)
- [`std::task::Waker::noop`](../../core/task/waker-struct/noop.md)

These APIs are now stable in const contexts:

- [`mem::size_of_val`](../../core/mem/size-of-val-function.md)
- [`mem::align_of_val`](../../core/mem/align-of-and-align-of-val.md)
- [`Layout::for_value`](../../core/alloc/layout-struct/new-for-value-and-for-value-raw.md#for_value)
- [`Layout::align_to`](../../core/alloc/layout-struct/align-to-and-adjust-alignment-to.md#align_to)
- [`Layout::pad_to_align`](../../core/alloc/layout-struct/padding-needed-for-and-pad-to-align.md#pad_to_align)
- [`Layout::extend`](../../core/alloc/layout-struct/extend-and-extend-packed.md#extend)
- [`Layout::array`](../../core/alloc/layout-struct/array-repeat-and-repeat-packed.md#array)
- [`std::mem::swap`](../../core/mem/swap-function.md)
- [`std::ptr::swap`](../../core/ptr/swap-function.md)
- [`NonNull::new`](../../core/ptr/non-null-struct/new-and-new-unchecked.md#new)
- [`HashMap::with_hasher`](../../std/collections/hash-map/hash-map-struct/with-hasher-with-capacity-and-hasher-and-hasher.md#with_hasher)
- [`HashSet::with_hasher`](../../std/collections/hash-set/hash-set-struct/with-hasher-with-capacity-and-hasher-and-hasher.md#with_hasher)
- [`BuildHasherDefault::new`](../../core/hash/build-hasher-default-struct.md#new)
- [`<float>::recip`](../../core/primitive-types/float-types/recip.md)
- [`<float>::to_degrees`](../../core/primitive-types/float-types/to-degrees-and-to-radians.md#to_degrees)
- [`<float>::to_radians`](../../core/primitive-types/float-types/to-degrees-and-to-radians.md#to_radians)
- [`<float>::max`](../../core/primitive-types/float-types/comparison-and-clamping/max-and-min.md#max)
- [`<float>::min`](../../core/primitive-types/float-types/comparison-and-clamping/max-and-min.md#min)
- [`<float>::clamp`](../../core/primitive-types/float-types/comparison-and-clamping/clamp.md)
- [`<float>::abs`](../../core/primitive-types/float-types/abs.md)
- [`<float>::signum`](../../core/primitive-types/float-types/signum.md)
- [`<float>::copysign`](../../core/primitive-types/float-types/copysign.md)
- [`MaybeUninit::write`](../../core/mem/maybe-uninit-union/write.md)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
