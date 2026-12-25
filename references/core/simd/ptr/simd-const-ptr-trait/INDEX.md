# `std::simd::ptr::SimdConstPtr` trait, with its methods

- Open when generic code is written over vectors of `*const T` and needs the address, offset or mask vector types. [`SimdConstPtr` trait with `Usize`, `Isize` and `Mask`](simd-const-ptr-trait-and-associated-types.md).
- Open when a vector of `*const T` changes its pointee type or must allow writes. [`SimdConstPtr`: `cast` and `cast_mut` with `CastPtr` and `MutPtr`](cast-and-cast-mut.md).
- Open when lanes of a `*const T` vector are tested for null before a gather. [`SimdConstPtr`: `is_null`](is-null.md).
- Open when integer addresses are taken from a vector of `*const T`, or replaced while provenance is kept. [`SimdConstPtr`: `addr`, `with_addr` and `expose_provenance`](addr-with-addr-and-expose-provenance.md).
- Open when every `*const T` in a vector moves by its own number of elements. [`SimdConstPtr`: `wrapping_offset`, `wrapping_add` and `wrapping_sub`](wrapping-offset-add-and-sub.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
