# `slice`: raw pointers, arrays and views as another type

- Open when passing the buffer of a slice to unsafe or foreign code, or asking how long the pointer stays valid. [`slice`: `as_ptr` and `as_mut_ptr`](as-ptr-and-as-mut-ptr.md).
- Open when an interface wants start and end pointers, or when testing whether a pointer lies inside a slice. [`slice`: `as_ptr_range` and `as_mut_ptr_range`](as-ptr-range-and-as-mut-ptr-range.md).
- Open when turning a slice of exactly `N` elements into an array reference, with `None` for any other length. [`slice`: `as_array` and `as_mut_array`](as-array-and-as-mut-array.md).
- Open when unsafe code views the aligned middle of a slice as another element type and handles both ends apart. [`slice`: `align_to` and `align_to_mut`](align-to-and-align-to-mut.md).
- Open when splitting a slice into aligned SIMD vectors with scalar elements before and after them. [`slice`: `as_simd` and `as_simd_mut`](as-simd-and-as-simd-mut.md).
- Open when getting a plain slice out of a container such as `Box<[T]>` or `Arc<[T]>`. [`slice`: `as_slice` and `as_mut_slice`](as-slice-and-as-mut-slice.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
