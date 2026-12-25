# `std::cell` module: interior mutability

- Open when data behind a shared reference must change and the right single-threaded container is not yet picked. [`std::cell` module: choosing between `Cell`, `RefCell` and `OnceCell`](cell-module.md).
- Open when deciding whether a shared value, cached result or reference count justifies a cell type instead of `&mut` access. [`std::cell`: when to choose interior mutability](when-to-choose-interior-mutability.md).
- Open when a small value is read, stored or swapped through a shared reference. [`std::cell::Cell` struct and its methods](cell-struct/INDEX.md).
- Open when a value behind a shared reference is borrowed with checks at run time. [`std::cell::RefCell` struct and its methods](ref-cell-struct/INDEX.md).
- Open when the guard of a shared `RefCell` borrow is narrowed to a part, split, copied or leaked. [`std::cell::Ref` struct and its methods](ref-struct/INDEX.md).
- Open when the guard of an exclusive `RefCell` borrow is narrowed to a part, split or leaked. [`std::cell::RefMut` struct and its methods](ref-mut-struct/INDEX.md).
- Open when a value is computed or set at most once and read many times in one thread. [`std::cell::OnceCell` struct and its methods](once-cell-struct/INDEX.md).
- Open when a value should be computed by a stored closure on first use in one thread. [`std::cell::LazyCell` struct and its methods](lazy-cell-struct/INDEX.md).
- Open when a new type with interior mutability is built from raw pointers in unsafe code. [`std::cell::UnsafeCell` struct and its methods](unsafe-cell-struct/INDEX.md).
- Open when unsafe code needs interior mutability in a type that must stay covariant. [`std::cell::CovariantUnsafeCell` struct and its methods](covariant-unsafe-cell-struct/INDEX.md).
- Open when interior mutability without built-in locking must be shared between threads. [`std::cell::SyncUnsafeCell` struct and its methods](sync-unsafe-cell-struct/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
