# APIs a project bans or cannot use

- Open when Clippy reports `clippy::disallowed_methods`, which flags a call to a method or function that `clippy.toml` disallows. [`clippy::disallowed_methods` (style)](disallowed-methods-lint.md).
- Open when Clippy reports `clippy::disallowed_types`, which flags the use of a type that `clippy.toml` disallows. [`clippy::disallowed_types` (style)](disallowed-types-lint.md).
- Open when Clippy reports `clippy::disallowed_macros`, which flags the use of a macro that `clippy.toml` disallows. [`clippy::disallowed_macros` (style)](disallowed-macros-lint.md).
- Open when Clippy reports `clippy::disallowed_fields`, which flags the use of a field that `clippy.toml` disallows. [`clippy::disallowed_fields` (style)](disallowed-fields-lint.md).
- Open when Clippy reports `clippy::incompatible_msrv`, which flags a function that is newer than the minimum supported Rust version of the crate. [`clippy::incompatible_msrv` (suspicious)](incompatible-msrv-lint.md).
- Open when Clippy reports `clippy::std_instead_of_core`, which flags items imported through `std` that `core` also offers. [`clippy::std_instead_of_core` (restriction)](std-instead-of-core-lint.md).
- Open when Clippy reports `clippy::std_instead_of_alloc`, which flags items imported through `std` that `alloc` also offers. [`clippy::std_instead_of_alloc` (restriction)](std-instead-of-alloc-lint.md).
- Open when Clippy reports `clippy::alloc_instead_of_core`, which flags items imported through `alloc` that `core` also offers. [`clippy::alloc_instead_of_core` (restriction)](alloc-instead-of-core-lint.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
