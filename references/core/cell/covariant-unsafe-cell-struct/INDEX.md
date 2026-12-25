# `std::cell::CovariantUnsafeCell` struct and its methods

- Open when the invariance of `UnsafeCell` over its contents is in the way. [`std::cell::CovariantUnsafeCell` struct](covariant-unsafe-cell-struct.md).
- Open when a value goes into the covariant cell or is taken back by consuming it. [`CovariantUnsafeCell`: `new` and `into_inner`](new-and-into-inner.md).
- Open when unsafe code needs a `NonNull` to the contents, starting from a reference or from a raw pointer to the cell. [`CovariantUnsafeCell`: raw pointers with `get` and `raw_get`](get-and-raw-get.md).
- Open when the wrapper is held exclusively and safe code can reach its contents. [`CovariantUnsafeCell`: `get_mut`](get-mut.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
