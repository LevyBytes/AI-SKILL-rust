# Rust 1.7.0 (2016-03-03): Libraries

* Stabilized APIs
  * `Path`
    * [`Path::strip_prefix`](../../std/path/path-struct/splitting/strip-prefix-and-trim-prefix.md#strip_prefix) (renamed from relative_from)
    * [`path::StripPrefixError`](../../std/path/strip-prefix-error-struct.md) (new error type returned from strip_prefix)
  * `Ipv4Addr`
    * [`Ipv4Addr::is_loopback`](../../core/net/ipv4-addr-struct/localhost-and-is-loopback.md#is_loopback)
    * [`Ipv4Addr::is_private`](../../core/net/ipv4-addr-struct/is-private.md)
    * [`Ipv4Addr::is_link_local`](../../core/net/ipv4-addr-struct/is-link-local.md)
    * [`Ipv4Addr::is_multicast`](../../core/net/ipv4-addr-struct/is-multicast.md)
    * [`Ipv4Addr::is_broadcast`](../../core/net/ipv4-addr-struct/broadcast-and-is-broadcast.md#is_broadcast)
    * [`Ipv4Addr::is_documentation`](../../core/net/ipv4-addr-struct/is-documentation.md)
  * `Ipv6Addr`
    * [`Ipv6Addr::is_unspecified`](../../core/net/ipv6-addr-struct/unspecified-and-is-unspecified.md#is_unspecified)
    * [`Ipv6Addr::is_loopback`](../../core/net/ipv6-addr-struct/localhost-and-is-loopback.md#is_loopback)
    * [`Ipv6Addr::is_multicast`](../../core/net/ipv6-addr-struct/is-multicast-and-multicast-scope.md#is_multicast)
  * `Vec`
    * [`Vec::as_slice`](../../alloc/vec/vec-struct/as-slice-and-as-mut-slice.md#as_slice)
    * [`Vec::as_mut_slice`](../../alloc/vec/vec-struct/as-slice-and-as-mut-slice.md#as_mut_slice)
  * `String`
    * [`String::as_str`](../../alloc/string/string-struct/conversions/as-str-and-as-mut-str.md#as_str)
    * [`String::as_mut_str`](../../alloc/string/string-struct/conversions/as-str-and-as-mut-str.md#as_mut_str)
  * Slices
    * `<[T]>::`[`clone_from_slice`](../../core/primitive-types/slice-type/filling-and-copying/clone-from-slice.md), which now requires the two slices to
    be the same length
    * `<[T]>::`[`sort_by_key`](../../alloc/slice/sort-by-key.md)
  * checked, saturated, and overflowing operations
    * [`i32::checked_rem`](../../core/primitive-types/integer-types/division/checked-div-and-checked-rem.md#checked_rem), [`i32::checked_neg`](../../core/primitive-types/integer-types/arithmetic/checked-neg-and-overflowing-neg.md#checked_neg), [`i32::checked_shl`](../../core/primitive-types/integer-types/shifts/checked-shl-and-overflowing-shl.md#checked_shl), [`i32::checked_shr`](../../core/primitive-types/integer-types/shifts/checked-shr-and-overflowing-shr.md#checked_shr)
    * [`i32::saturating_mul`](../../core/primitive-types/integer-types/arithmetic/saturating-mul-and-wrapping-mul.md#saturating_mul)
    * [`i32::overflowing_add`](../../core/primitive-types/integer-types/arithmetic/checked-add-and-overflowing-add.md#overflowing_add), [`i32::overflowing_sub`](../../core/primitive-types/integer-types/arithmetic/checked-sub-and-overflowing-sub.md#overflowing_sub), [`i32::overflowing_mul`](../../core/primitive-types/integer-types/arithmetic/checked-mul-and-overflowing-mul.md#overflowing_mul), [`i32::overflowing_div`](../../core/primitive-types/integer-types/division/overflowing-div-and-overflowing-rem.md#overflowing_div)
    * [`i32::overflowing_rem`](../../core/primitive-types/integer-types/division/overflowing-div-and-overflowing-rem.md#overflowing_rem), [`i32::overflowing_neg`](../../core/primitive-types/integer-types/arithmetic/checked-neg-and-overflowing-neg.md#overflowing_neg), [`i32::overflowing_shl`](../../core/primitive-types/integer-types/shifts/checked-shl-and-overflowing-shl.md#overflowing_shl), [`i32::overflowing_shr`](../../core/primitive-types/integer-types/shifts/checked-shr-and-overflowing-shr.md#overflowing_shr)
    * [`u32::checked_rem`](../../core/primitive-types/integer-types/division/checked-div-and-checked-rem.md#checked_rem), [`u32::checked_neg`](../../core/primitive-types/integer-types/arithmetic/checked-neg-and-overflowing-neg.md#checked_neg), [`u32::checked_shl`](../../core/primitive-types/integer-types/shifts/checked-shl-and-overflowing-shl.md#checked_shl), [`u32::checked_shl`](../../core/primitive-types/integer-types/shifts/checked-shl-and-overflowing-shl.md#checked_shl)
    * [`u32::saturating_mul`](../../core/primitive-types/integer-types/arithmetic/saturating-mul-and-wrapping-mul.md#saturating_mul)
    * [`u32::overflowing_add`](../../core/primitive-types/integer-types/arithmetic/checked-add-and-overflowing-add.md#overflowing_add), [`u32::overflowing_sub`](../../core/primitive-types/integer-types/arithmetic/checked-sub-and-overflowing-sub.md#overflowing_sub), [`u32::overflowing_mul`](../../core/primitive-types/integer-types/arithmetic/checked-mul-and-overflowing-mul.md#overflowing_mul), [`u32::overflowing_div`](../../core/primitive-types/integer-types/division/overflowing-div-and-overflowing-rem.md#overflowing_div)
    * [`u32::overflowing_rem`](../../core/primitive-types/integer-types/division/overflowing-div-and-overflowing-rem.md#overflowing_rem), [`u32::overflowing_neg`](../../core/primitive-types/integer-types/arithmetic/checked-neg-and-overflowing-neg.md#overflowing_neg), [`u32::overflowing_shl`](../../core/primitive-types/integer-types/shifts/checked-shl-and-overflowing-shl.md#overflowing_shl), [`u32::overflowing_shr`](../../core/primitive-types/integer-types/shifts/checked-shr-and-overflowing-shr.md#overflowing_shr)
    * and checked, saturated, and overflowing operations for other primitive types
  * FFI
    * [`ffi::IntoStringError`](../../alloc/ffi-c-str/into-string-error-struct.md)
    * [`CString::into_string`](../../alloc/ffi-c-str/cstring-struct/into-string-and-try-from.md#into_string)
    * [`CString::into_bytes`](../../alloc/ffi-c-str/cstring-struct/into-bytes-and-into-bytes-with-nul.md#into_bytes)
    * [`CString::into_bytes_with_nul`](../../alloc/ffi-c-str/cstring-struct/into-bytes-and-into-bytes-with-nul.md#into_bytes_with_nul)
    * `From<CString> for Vec<u8>`
  * `IntoStringError`
    * [`IntoStringError::into_cstring`](../../alloc/ffi-c-str/into-string-error-struct.md#into_cstring)
    * [`IntoStringError::utf8_error`](../../alloc/ffi-c-str/into-string-error-struct.md#utf8_error)
    * `Error for IntoStringError`
  * Hashing
    * [`std::hash::BuildHasher`](../../core/hash/build-hasher-trait/build-hasher-trait-and-hasher-type.md)
    * [`BuildHasher::Hasher`](../../core/hash/hasher-trait/hasher-trait.md)
    * [`BuildHasher::build_hasher`](../../core/hash/build-hasher-trait/build-hasher-method.md)
    * [`std::hash::BuildHasherDefault`](../../core/hash/build-hasher-default-struct.md)
    * [`HashMap::with_hasher`](../../std/collections/hash-map/hash-map-struct/with-hasher-with-capacity-and-hasher-and-hasher.md#with_hasher)
    * [`HashMap::with_capacity_and_hasher`](../../std/collections/hash-map/hash-map-struct/with-hasher-with-capacity-and-hasher-and-hasher.md#with_capacity_and_hasher)
    * [`HashSet::with_hasher`](../../std/collections/hash-set/hash-set-struct/with-hasher-with-capacity-and-hasher-and-hasher.md#with_hasher)
    * [`HashSet::with_capacity_and_hasher`](../../std/collections/hash-set/hash-set-struct/with-hasher-with-capacity-and-hasher-and-hasher.md#with_capacity_and_hasher)
    * [`std::collections::hash_map::RandomState`](../../std/collections/hash-map/random-state-struct.md)
    * [`RandomState::new`](../../std/collections/hash-map/random-state-struct.md#new)
* [Validating UTF-8 is faster by a factor of between 7 and 14x for
  ASCII input](https://github.com/rust-lang/rust/pull/30740). This means that creating `String`s and `str`s
  from bytes is faster.
* [The performance of `LineWriter` (and thus `io::stdout`) was
  improved by using `memchr` to search for newlines](https://github.com/rust-lang/rust/pull/30381).
* [`f32::to_degrees` and `f32::to_radians` are stable](https://github.com/rust-lang/rust/pull/30672). The
  `f64` variants were stabilized previously.
* [`BTreeMap` was rewritten to use less memory and improve the performance
  of insertion and iteration, the latter by as much as 5x](https://github.com/rust-lang/rust/pull/30426).
* [`BTreeSet` and its iterators, `Iter`, `IntoIter`, and `Range` are
  covariant over their contained type](https://github.com/rust-lang/rust/pull/30998).
* [`LinkedList` and its iterators, `Iter` and `IntoIter` are covariant
  over their contained type](https://github.com/rust-lang/rust/pull/30663).
* [`str::replace` now accepts a `Pattern`](https://github.com/rust-lang/rust/pull/29498), like other string
  searching methods.
* [`Any` is implemented for unsized types](https://github.com/rust-lang/rust/pull/30928).
* [`Hash` is implemented for `Duration`](https://github.com/rust-lang/rust/pull/30818).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
