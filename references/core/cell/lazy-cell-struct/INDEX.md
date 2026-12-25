# `std::cell::LazyCell` struct and its methods

- Open when a value should be computed by one fixed closure when it is first dereferenced. [`std::cell::LazyCell` struct and how it relates to `OnceCell`](lazy-cell-struct.md).
- Open when a value should be computed on first use, or start out already initialized. [`LazyCell`: creating with `new`, `Default` and `From`](new-default-and-from.md).
- Open when the cell is no longer needed and either the computed value or the unused closure should be recovered. [`LazyCell`: `into_inner`](into-inner.md).
- Open when the closure must run now, or when checking what a panic inside it does to later accesses. [`LazyCell`: forcing initialization with `force`, `force_mut` and dereferencing](force-and-force-mut.md).
- Open when code wants the value only if it was already computed, without running the closure. [`LazyCell`: `get` and `get_mut`](get-and-get-mut.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
