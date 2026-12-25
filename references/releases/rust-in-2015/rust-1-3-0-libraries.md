# Rust 1.3.0 (2015-09-17): Libraries

* The [`Duration`](../../core/duration-struct/duration-struct.md) API, [has been stabilized](https://github.com/rust-lang/rust/pull/26818), as well as the
  `std::time` module, which presently contains only `Duration`.
* `Box<str>` and `Box<[T]>` both implement `Clone`.
* The owned C string, [`CString`](../../alloc/ffi-c-str/cstring-struct/cstring-struct.md), implements [`Borrow`](../../core/borrow-trait/borrow-trait-and-method.md) and the
  borrowed C string, [`CStr`](../../core/ffi/cstr-struct/cstr-struct.md), implements [`ToOwned`](../../alloc/borrow-module-and-to-owned.md). The two of
  these allow C strings to be borrowed and cloned in generic code.
* [`CStr`](../../core/ffi/cstr-struct/cstr-struct.md) implements [`Debug`](../../core/fmt/debug-trait/debug-trait.md).
* [`AtomicPtr`](http://doc.rust-lang.org/nightly/std/sync/atomic/struct.AtomicPtr.html) implements [`Debug`](../../core/fmt/debug-trait/debug-trait.md).
* [`Error`](../../core/error/error-trait/error-trait.md) trait objects [can be downcast to their concrete types](https://github.com/rust-lang/rust/pull/24793)
  in many common configurations, using the [`is`](../../core/error/error-trait/downcasting.md#is), [`downcast`](../../alloc/io/error-into-inner-and-downcast.md#downcast),
  [`downcast_ref`](../../core/error/error-trait/downcasting.md#downcast_ref) and [`downcast_mut`](../../core/error/error-trait/downcasting.md#downcast_mut) methods, similarly to the
  [`Any`](../../core/any/any-trait/any-trait-and-type-id.md) trait.
* Searching for substrings now [employs the two-way algorithm](https://github.com/rust-lang/rust/pull/26327)
  instead of doing a naive search. This gives major speedups to a
  number of methods, including [`contains`](../../core/primitive-types/str-type/searching/contains-starts-with-and-ends-with.md#contains), [`find`](../../core/primitive-types/str-type/searching/find-and-rfind.md#find),
  [`rfind`](../../core/primitive-types/str-type/searching/find-and-rfind.md#rfind), [`split`](../../core/primitive-types/str-type/splitting/split.md). [`starts_with`](../../core/primitive-types/str-type/searching/contains-starts-with-and-ends-with.md#starts_with) and
  [`ends_with`](../../core/primitive-types/str-type/searching/contains-starts-with-and-ends-with.md#ends_with) are also faster.
* The performance of `PartialEq` for slices is [much faster](https://github.com/rust-lang/rust/pull/26884).
* The [`Hash`](../../core/hash/hash-trait/hash-trait.md) trait offers the default method, [`hash_slice`](../../core/hash/hash-trait/hash-and-hash-slice.md#hash_slice), which
  is overridden and optimized by the implementations for scalars.
* The [`Hasher`](../../core/hash/hasher-trait/hasher-trait.md) trait now has a number of specialized `write_*`
  methods for primitive types, for efficiency.
* The I/O-specific error type, [`std::io::Error`](../../core/io/error-struct/error-struct.md), gained a set of
  methods for accessing the 'inner error', if any: [`get_ref`](../../core/io/error-struct/get-ref-and-get-mut.md#get_ref),
  [`get_mut`](../../core/io/error-struct/get-ref-and-get-mut.md#get_mut), [`into_inner`](../../alloc/io/error-into-inner-and-downcast.md#into_inner). As well, the implementation
  of [`std::error::Error::cause`](../../core/io/error-struct/error-struct.md) also delegates to the inner
  error.
* [`process::Child`](../../std/process/child-struct/child-struct.md) gained the [`id`](../../std/process/child-struct/id.md) method, which returns a
  `u32` representing the platform-specific process identifier.
* The [`connect`](http://doc.rust-lang.org/nightly/std/slice/trait.SliceConcatExt.html#method.connect) method on slices is deprecated, replaced by the new
  [`join`](http://doc.rust-lang.org/nightly/std/slice/trait.SliceConcatExt.html#method.join) method (note that both of these are on the *unstable*
  [`SliceConcatExt`](http://doc.rust-lang.org/nightly/std/slice/trait.SliceConcatExt.html) trait, but through the magic of the prelude are
  available to stable code anyway).
* The [`Div`](../../core/ops/arithmetic-operators/div-trait.md) operator is implemented for [`Wrapping`](../../core/num/wrapping-struct/wrapping-struct.md) types.
* [`DerefMut` is implemented for `String`](https://github.com/rust-lang/rust/pull/26241).
* Performance of SipHash (the default hasher for `HashMap`) is
  [better for long data](https://github.com/rust-lang/rust/pull/27280).
* [`AtomicPtr`](http://doc.rust-lang.org/nightly/std/sync/atomic/struct.AtomicPtr.html) implements [`Send`](../../core/marker/send-trait.md).
* The [`read_to_end`](../../alloc/io/read-trait/read-to-end.md) implementations for [`Stdin`](../../std/io/stdin-struct/stdin-struct.md) and [`File`](../../std/fs/file-struct/file-struct.md)
  are now [specialized to use uninitialized buffers for increased
  performance](https://github.com/rust-lang/rust/pull/26950).
* Lifetime parameters of foreign functions [are now resolved
  properly](https://github.com/rust-lang/rust/pull/26588).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
