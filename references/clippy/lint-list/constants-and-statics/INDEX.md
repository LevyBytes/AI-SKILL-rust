# `const`, `static`, lazy values and old numeric constants

- Open when Clippy reports `clippy::declare_interior_mutable_const`, which flags a `const` whose value has interior mutability, such as an atomic. [`clippy::declare_interior_mutable_const` (suspicious)](declare-interior-mutable-const-lint.md).
- Open when Clippy reports `clippy::borrow_interior_mutable_const`, which flags a borrow of a `const` with interior mutability, such as a `const` that holds a `Cell` or an atomic. [`clippy::borrow_interior_mutable_const` (style)](borrow-interior-mutable-const-lint.md).
- Open when Clippy reports `clippy::missing_const_for_fn`, which flags functions and methods that could be `const`. [`clippy::missing_const_for_fn` (nursery)](missing-const-for-fn-lint.md).
- Open when Clippy reports `clippy::missing_const_for_thread_local`, which flags `thread_local!` initializers that could be `const`. [`clippy::missing_const_for_thread_local` (perf)](missing-const-for-thread-local-lint.md).
- Open when Clippy reports `clippy::non_std_lazy_statics`, which flags `lazy_static!` and `once_cell::sync::Lazy`, where `std::sync::LazyLock` would do. [`clippy::non_std_lazy_statics` (pedantic)](non-std-lazy-statics-lint.md).
- Open when Clippy reports `clippy::large_const_arrays`, which flags large `const` arrays that should be `static`. [`clippy::large_const_arrays` (perf)](large-const-arrays-lint.md).
- Open when Clippy reports `clippy::redundant_static_lifetimes`, which flags `&'static` in the type of a `const` or `static`, where the lifetime can be left out. [`clippy::redundant_static_lifetimes` (style)](redundant-static-lifetimes-lint.md).
- Open when Clippy reports `clippy::legacy_numeric_constants`, which flags old number constants such as `std::u32::MAX` or `u32::max_value()`, where `u32::MAX` would do. [`clippy::legacy_numeric_constants` (style)](legacy-numeric-constants-lint.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
