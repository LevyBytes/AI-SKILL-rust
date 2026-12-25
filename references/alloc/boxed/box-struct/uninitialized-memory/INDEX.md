# `Box`: uninitialized and zeroed memory

- Open when a boxed value is initialized in place after its allocation. [`Box`: allocating uninitialized memory with `new_uninit` and `try_new_uninit`](new-uninit-and-try-new-uninit.md).
- Open when a boxed value is valid when all its bytes are `0` and should start that way. [`Box`: allocating zeroed memory with `new_zeroed` and `try_new_zeroed`](new-zeroed-and-try-new-zeroed.md).
- Open when a value is built in place in memory that a given allocator provides. [`Box`: uninitialized memory from a custom allocator with `new_uninit_in` and `try_new_uninit_in`](new-uninit-in-and-try-new-uninit-in.md).
- Open when memory filled with `0` bytes for one value comes from a given allocator. [`Box`: zeroed memory from a custom allocator with `new_zeroed_in` and `try_new_zeroed_in`](new-zeroed-in-and-try-new-zeroed-in.md).
- Open when a heap buffer of a length known at run time is filled element by element. [`Box`: uninitialized slices with `new_uninit_slice` and `try_new_uninit_slice`](new-uninit-slice-and-try-new-uninit-slice.md).
- Open when a heap buffer of a run-time length should start with every byte `0`. [`Box`: zeroed slices with `new_zeroed_slice` and `try_new_zeroed_slice`](new-zeroed-slice-and-try-new-zeroed-slice.md).
- Open when a heap buffer of a run-time length is taken from a given allocator and filled afterwards. [`Box`: uninitialized slices from a custom allocator with `new_uninit_slice_in` and `try_new_uninit_slice_in`](new-uninit-slice-in-and-fallible-variant.md).
- Open when a given allocator provides a buffer of a run-time length filled with `0` bytes. [`Box`: zeroed slices from a custom allocator with `new_zeroed_slice_in` and `try_new_zeroed_slice_in`](new-zeroed-slice-in-and-fallible-variant.md).
- Open when a box or boxed slice of `MaybeUninit` has been filled and should become a `Box<T>` or `Box<[T]>`. [`Box`: finishing a `MaybeUninit` box with `assume_init` and `write`](assume-init-and-write.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
