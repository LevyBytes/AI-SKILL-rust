# `std::simd::ptr::SimdMutPtr` trait, with its methods

- Open when generic code is written over vectors of `*mut T` and needs the address, offset or mask vector types. [`SimdMutPtr` trait with `Usize`, `Isize` and `Mask`](simd-mut-ptr-trait-and-associated-types.md).
- Open when a vector of `*mut T` changes its pointee type or is only read from now on. [`SimdMutPtr`: `cast` and `cast_const` with `CastPtr` and `ConstPtr`](cast-and-cast-const.md).
- Open when lanes of a `*mut T` vector are tested for null before a scatter. [`SimdMutPtr`: `is_null`](is-null.md).
- Open when integer addresses are taken from a vector of `*mut T`, or replaced while provenance is kept. [`SimdMutPtr`: `addr`, `with_addr` and `expose_provenance`](addr-with-addr-and-expose-provenance.md).
- Open when every `*mut T` in a vector moves by its own number of elements. [`SimdMutPtr`: `wrapping_offset`, `wrapping_add` and `wrapping_sub`](wrapping-offset-add-and-sub.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
