# `pointer`: raw slices `*const [T]` and pointers to arrays

- Open when building a raw slice from an element pointer and a length. [`pointer`: `cast_slice` on `*const T` and `*mut T`](cast-slice.md).
- Open when reading the element count of a raw slice, even one that is null or unaligned. [`*const [T]` and `*mut [T]`: `len` and `is_empty`](len-and-is-empty.md).
- Open when getting the pointer to the first element of a raw slice. [`*const [T]` and `*mut [T]`: `as_ptr` and `as_mut_ptr`](as-ptr-and-as-mut-ptr-on-raw-slices.md).
- Open when getting a pointer to `[T; N]` from an element pointer, or from a raw slice of exactly that length. [`pointer`: `cast_array`, `as_array` and `as_mut_array`](cast-array-as-array-and-as-mut-array.md).
- Open when getting a pointer to one element or a subrange of a raw slice without making a reference. [`*const [T]` and `*mut [T]`: `get_unchecked` and `get_unchecked_mut`](get-unchecked-and-get-unchecked-mut.md).
- Open when borrowing the memory of a raw slice for reading as `Option<&[MaybeUninit<T>]>`. [`*const [T]` and `*mut [T]`: `as_uninit_slice`](as-uninit-slice.md).
- Open when going from a pointer to an array to its first element or to a raw slice over it. [`*const [T; N]` and `*mut [T; N]`: `as_ptr`, `as_mut_ptr`, `as_slice` and `as_mut_slice`](as-ptr-and-as-slice-on-array-pointers.md).
- Open when dividing a mutable raw slice in two at an index, with or without the bounds check. [`*mut [T]`: `split_at_mut` and `split_at_mut_unchecked`](split-at-mut-and-split-at-mut-unchecked.md).
- Open when borrowing the memory of a raw slice for writing as `Option<&mut [MaybeUninit<T>]>`. [`*mut [T]`: `as_uninit_slice_mut`](as-uninit-slice-mut.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
