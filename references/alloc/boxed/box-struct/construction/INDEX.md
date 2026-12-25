# `Box`: construction

- Open when a value moves to the heap, and a failed allocation should abort or come back as an error. [`Box`: allocating a value with `new` and `try_new`](new-and-try-new.md).
- Open when a boxed value must not move in memory, so it needs a `Pin<Box<T>>`. [`Box`: pinned boxes with `pin`, `pin_in` and `into_pin`](pin-pin-in-and-into-pin.md).
- Open when a boxed value should live in an allocator other than the global one, or code needs the allocator a box holds. [`Box`: using a custom allocator with `new_in`, `try_new_in` and `allocator`](new-in-try-new-in-and-allocator.md).
- Open when a reference, possibly to a slice or another unsized type, should become an owned box. [`Box`: cloning a borrowed value with `clone_from_ref`, `try_clone_from_ref`, `clone_from_ref_in` and `try_clone_from_ref_in`](clone-from-ref-and-variants.md).
- Open when a box should hold the default value of its type, or an empty slice. [`Box`: default values with `Default`](impl-default.md).
- Open when a boxed value or boxed slice is duplicated, or overwritten without a new allocation. [`Box`: copying with `Clone` and `clone_from`](impl-clone.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
