# `std::sync::LazyLock` struct, with its methods

- Open when reading the declaration and main documentation of `LazyLock`, a value which is initialized on the first access. [`std::sync::LazyLock` struct](lazy-lock-struct.md).
- Open when declaring a lazily computed `static`, or one that already holds its value. [`LazyLock`: `new`, `Default` and `From`](new-default-and-from.md).
- Open when `LazyLock` code must consume this `LazyLock` returning the stored value. [`LazyLock`: `into_inner`](into-inner.md).
- Open when changing a lazy value through `&mut` and initializing it first if needed. [`LazyLock`: `force_mut` and `DerefMut`](force-mut-and-deref-mut.md).
- Open when the first access should run the initializer now, or a poisoned lazy value panics on access. [`LazyLock`: `force` and `Deref`](force-and-deref.md).
- Open when checking for the value without triggering its initializer. [`LazyLock`: `get` and `get_mut`](get-and-get-mut.md).
- Open when unsafe code already knows the lazy value exists and skips the check. [`LazyLock`: `get_unchecked` and `get_unchecked_mut`](get-unchecked-and-get-unchecked-mut.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
