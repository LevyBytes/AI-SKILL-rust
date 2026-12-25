# `Arc`: construction

- Open when a value needs several owners, and a failed allocation should abort or come back as an error. [`Arc`: allocating a value with `new` and `try_new`](new-and-try-new.md).
- Open when a shared value must hold a `Weak` pointer to itself from the start. [`Arc`: `new_cyclic`](new-cyclic.md).
- Open when a shared value must not move in memory, so it needs a `Pin<Arc<T>>`. [`Arc`: pinned pointers with `pin`, `try_pin`, `pin_in` and `try_pin_in`](pin-and-pin-in.md).
- Open when a shared value should live in an allocator other than the global one, or code needs the allocator it was made with. [`Arc`: using a custom allocator with `new_in`, `try_new_in` and `allocator`](new-in-try-new-in-and-allocator.md).
- Open when a shared value that holds a `Weak` pointer to itself is created in a custom allocator. [`Arc`: `new_cyclic_in`](new-cyclic-in.md).
- Open when a reference, possibly to a slice or another unsized type, should become a shared pointer. [`Arc`: cloning a borrowed value with `clone_from_ref`, `try_clone_from_ref`, `clone_from_ref_in` and `try_clone_from_ref_in`](clone-from-ref-and-variants.md).
- Open when a shared pointer should hold the default value of its type, an empty `str`, `CStr` or slice. [`Arc`: default values with `Default`](impl-default.md).
- Open when `collect` should build a shared slice and the number of allocations matters. [`Arc`: collecting an iterator into `Arc<[T]>`](impl-from-iterator.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
