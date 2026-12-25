# `[MaybeUninit<T>]` slices

- Open when initializing an uninitialized buffer from a slice of `Copy` elements. [`[MaybeUninit<T>]`: `write_copy_of_slice`](write-copy-of-slice.md).
- Open when initializing an uninitialized buffer by cloning elements that are not `Copy`, or asking what is dropped when a clone panics. [`[MaybeUninit<T>]`: `write_clone_of_slice`](write-clone-of-slice.md).
- Open when initializing every element of a buffer with clones of one value. [`[MaybeUninit<T>]`: `write_filled`](write-filled.md).
- Open when initializing a buffer with values that a closure computes from the index. [`[MaybeUninit<T>]`: `write_with`](write-with.md).
- Open when initializing every element of a buffer with `Default::default()`. [`[MaybeUninit<T>]`: `write_default`](write-default.md).
- Open when initializing a buffer from an iterator that may end early, and getting the initialized part and the rest. [`[MaybeUninit<T>]`: `write_iter`](write-iter.md).
- Open when viewing a buffer as possibly uninitialized bytes, padding included. [`[MaybeUninit<T>]`: `as_bytes` and `as_bytes_mut`](as-bytes-and-as-bytes-mut.md).
- Open when a buffer is fully initialized and unsafe code reads, changes or drops its values. [`[MaybeUninit<T>]`: `assume_init_ref`, `assume_init_mut` and `assume_init_drop`](assume-init-ref-mut-and-drop.md).
- Open when carving aligned memory of another type out of an uninitialized buffer, as a bump allocator does. [`[MaybeUninit<T>]`: `align_to_uninit_mut`](align-to-uninit-mut.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
