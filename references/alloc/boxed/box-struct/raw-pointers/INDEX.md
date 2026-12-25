# `Box`: raw pointers

- Open when a raw pointer that `into_raw` returned, or one to a matching allocation, becomes a box again. [`Box`: `from_raw`](from-raw.md).
- Open when a `NonNull` pointer that `into_non_null` returned, or one to a matching allocation, becomes a box again. [`Box`: `from_non_null`](from-non-null.md).
- Open when a box gives up ownership and its value is freed later through a `*mut T`. [`Box`: `into_raw`](into-raw.md).
- Open when a box gives up ownership and its value is freed later through a `NonNull<T>`. [`Box`: `into_non_null`](into-non-null.md).
- Open when a raw pointer to memory of a given allocator becomes a box again. [`Box`: `from_raw_in`](from-raw-in.md).
- Open when a box is rebuilt from a `NonNull` pointer together with the allocator that owns the memory. [`Box`: `from_non_null_in`](from-non-null-in.md).
- Open when a box is taken apart into a raw pointer and its allocator. [`Box`: `into_raw_with_allocator`](into-raw-with-allocator.md).
- Open when a box is taken apart into a `NonNull` pointer and its allocator. [`Box`: `into_non_null_with_allocator`](into-non-null-with-allocator.md).
- Open when unsafe code needs a `*const T` or `*mut T` to a boxed value while the box keeps ownership. [`Box`: raw pointers to the contents with `as_ptr` and `as_mut_ptr`](as-ptr-and-as-mut-ptr.md).
- Open when unsafe code needs a `NonNull<T>` to a boxed value while the box keeps ownership. [`Box`: `as_non_null`](as-non-null.md).
- Open when a boxed value should live for the rest of the program as `&'static mut T`. [`Box`: `leak`](leak.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
