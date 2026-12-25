# `Arc`: uninitialized and zeroed memory

- Open when a shared value is initialized in place after its allocation. [`Arc`: allocating uninitialized memory with `new_uninit` and `try_new_uninit`](new-uninit-and-try-new-uninit.md).
- Open when a shared value is valid when all its bytes are `0` and should start that way. [`Arc`: allocating zeroed memory with `new_zeroed` and `try_new_zeroed`](new-zeroed-and-try-new-zeroed.md).
- Open when a shared value is built in place in memory that a given allocator provides. [`Arc`: uninitialized memory from a custom allocator with `new_uninit_in` and `try_new_uninit_in`](new-uninit-in-and-try-new-uninit-in.md).
- Open when memory filled with `0` bytes for one shared value comes from a given allocator. [`Arc`: zeroed memory from a custom allocator with `new_zeroed_in` and `try_new_zeroed_in`](new-zeroed-in-and-try-new-zeroed-in.md).
- Open when a atomically reference-counted buffer of a run-time length is filled element by element. [`Arc`: uninitialized slices with `new_uninit_slice` and `new_uninit_slice_in`](new-uninit-slice-and-new-uninit-slice-in.md).
- Open when a atomically reference-counted buffer of a run-time length should start with every byte `0`. [`Arc`: zeroed slices with `new_zeroed_slice` and `new_zeroed_slice_in`](new-zeroed-slice-and-new-zeroed-slice-in.md).
- Open when shared memory has been filled and should become an `Arc<T>` or `Arc<[T]>`. [`Arc`: finishing a `MaybeUninit` value or slice with `assume_init`](assume-init.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
