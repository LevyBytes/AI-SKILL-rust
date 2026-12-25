# Unstable language features: macros, attributes and diagnostics

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | What it allows | Tracking issue |
| --- | --- | --- |
| `allow_internal_unsafe` | Allows using `#[allow_internal_unsafe]`. This is an attribute on `macro_rules!` and can't use the attribute handling below (it has to be checked before expansion possibly makes macros disappear). | none |
| `allow_internal_unstable` | Allows using `#[allow_internal_unstable]`. This is an attribute on `macro_rules!` and can't use the attribute handling below (it has to be checked before expansion possibly makes macros disappear). | none |
| `builtin_syntax` | Allows builtin # foo() syntax | [#110680](https://github.com/rust-lang/rust/issues/110680) |
| `compiler_builtins` | Not described upstream | none |
| `contracts` | Allows use of contracts attributes. | [#128044](https://github.com/rust-lang/rust/issues/128044) |
| `contracts_internals` | Allows access to internal machinery used to implement contracts. | [#128044](https://github.com/rust-lang/rust/issues/128044) |
| `custom_inner_attributes` | Allows non-builtin attributes in inner attribute position. | [#54726](https://github.com/rust-lang/rust/issues/54726) |
| `decl_macro` | Allows declarative macros 2.0 (`macro`). | [#39412](https://github.com/rust-lang/rust/issues/39412) |
| `deprecated_suggestion` | Allows having using `suggestion` in the `#[deprecated]` attribute. | [#94785](https://github.com/rust-lang/rust/issues/94785) |
| `derive_from` | Allows deriving the From trait on single-field structs. | [#144889](https://github.com/rust-lang/rust/issues/144889) |
| `diagnostic_on_const` | Allows giving non-const impls custom diagnostic messages if attempted to be used as const | [#143874](https://github.com/rust-lang/rust/issues/143874) |
| `diagnostic_on_type_error` | Allows giving custom types diagnostic messages on type errors | [#155382](https://github.com/rust-lang/rust/issues/155382) |
| `diagnostic_opaque` | Used by macros to not show their bodies in error messages. No-op with `-Z macro-backtrace`. | [#158813](https://github.com/rust-lang/rust/issues/158813) |
| `export_stable` | Allows using `#[export_stable]` which indicates that an item is exportable. | [#139939](https://github.com/rust-lang/rust/issues/139939) |
| `fmt_debug` | Controlling the behavior of fmt::Debug | [#129709](https://github.com/rust-lang/rust/issues/129709) |
| `fundamental` | Allows using the `#[fundamental]` attribute. | [#29635](https://github.com/rust-lang/rust/issues/29635) |
| `generic_assert` | Outputs useful `assert!` messages | none |
| `large_assignments` | Allows setting the threshold for the `large_assignments` lint. | [#83518](https://github.com/rust-lang/rust/issues/83518) |
| `macro_attr` | Allow `macro_rules!` attribute rules | [#143547](https://github.com/rust-lang/rust/issues/143547) |
| `macro_derive` | Allow `macro_rules!` derive rules | [#143549](https://github.com/rust-lang/rust/issues/143549) |
| `macro_guard_matcher` | Allow `$x:guard` matcher in macros | [#153104](https://github.com/rust-lang/rust/issues/153104) |
| `multiple_supertrait_upcastable` | Allows the `multiple_supertrait_upcastable` lint. | [#150833](https://github.com/rust-lang/rust/issues/150833) |
| `must_not_suspend` | Allows the `#[must_not_suspend]` attribute. | [#83310](https://github.com/rust-lang/rust/issues/83310) |
| `non_exhaustive_omitted_patterns_lint` | Allows using the `non_exhaustive_omitted_patterns` lint. | [#89554](https://github.com/rust-lang/rust/issues/89554) |
| `prelude_import` | Allows using `#[prelude_import]` on glob `use` items. | none |
| `proc_macro_hygiene` | Allows macro attributes on expressions and statements. | [#54727](https://github.com/rust-lang/rust/issues/54727) |
| `rustdoc_internals` | Allows using internal rustdoc features like `doc(keyword)`. | [#90418](https://github.com/rust-lang/rust/issues/90418) |
| `rustdoc_missing_doc_code_examples` | Allows using the `rustdoc::missing_doc_code_examples` lint | [#101730](https://github.com/rust-lang/rust/issues/101730) |
| `staged_api` | Allows using the `#[stable]` and `#[unstable]` attributes. | none |
| `stmt_expr_attributes` | Allows attributes on expressions and non-item statements. | [#15701](https://github.com/rust-lang/rust/issues/15701) |
| `test_unstable_lint` | Added for testing unstable lints; perma-unstable. | none |
| `unqualified_local_imports` | Helps with formatting for `group_imports = "StdExternalCrate"`. | [#138299](https://github.com/rust-lang/rust/issues/138299) |
| `where_clause_attrs` | Allows use of attributes in `where` clauses. | [#115590](https://github.com/rust-lang/rust/issues/115590) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/language-features.html), generated from source.
