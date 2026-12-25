# `core::prelude` module: editions and prelude macros

- Open when a `no_std` crate gets names without importing them, or a module path belongs to one edition. [`core::prelude` with `v1`, `rust_2015`, `rust_2018`, `rust_2021` and `rust_2024`](core-prelude-and-editions.md).
- Open when nightly code compiles an item only if a path exists, derives a trait for `const` use, or matches through a smart pointer. [Unstable macros of the prelude: `cfg_accessible`, `cfg_eval`, `derive_const`, `define_opaque`, `type_ascribe` and `deref`](cfg-derive-const-type-ascribe-and-deref-macros.md).
- Open when a static should serve as the program's allocator, or a function should run when allocation fails. [`#[global_allocator]` and `#[alloc_error_handler]` macros](allocator-attribute-macros.md).
- Open when looking up the declaration of an attribute that marks unit tests or benchmarks. [`#[test]`, `#[bench]` and `#[test_case]` macros](test-attribute-macros.md).
- Open when an item should get an attribute macro that can override it. [`eii`, `unsafe_eii` and `eii_declaration` macros](externally-implementable-items.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
