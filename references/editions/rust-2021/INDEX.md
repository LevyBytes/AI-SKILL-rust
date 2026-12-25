# Rust 2021

- Open when asking from which toolchain on `edition = "2021"` works, and what theme its changes share. [Rust 2021: release version](rust-2021-release.md).
- Open when the lint `rust_2021_prelude_collisions` reports a call, or a conversion trait no longer needs an import. [Additions to the prelude: `TryInto`, `TryFrom` and `FromIterator`](additions-to-the-prelude.md).
- Open when a `try_into` or similar call becomes ambiguous, on a trait, a `dyn Trait` object or an inherent method. [Prelude conflicts: migration needed and no migration needed](prelude-method-conflicts.md).
- Open when `array.into_iter()` yields values instead of references, or the lint `array_into_iter` fires. [`IntoIterator` for arrays](into-iterator-for-arrays.md).
- Open when `panic!("{}")` or `panic!(value)` with a single argument is an error, or `panic_any` is suggested. [Panic macro consistency](panic-macro-consistency.md).
- Open when a macro receives `z"text"` or `ident#name` as one token and needs a space between. [Reserved syntax: prefixes before strings, characters and `#`](reserved-syntax.md).
- Open when a keyword is needed as a lifetime name, written as `'r#fn`, or a macro receives it. [Raw lifetimes](raw-lifetimes.md).
- Open when `Box<Trait>` without `dyn`, or `0...9` in a pattern, no longer compiles. [Warnings promoted to errors: bare trait objects and `...` range patterns](warnings-promoted-to-errors.md).
- Open when a `$x:pat` fragment is followed by a vertical bar and the macro is rejected. [Or patterns in macro-rules: `pat` and `pat_param`](or-patterns-in-macro-rules.md).
- Open when replacing manual `CStr` construction by `c"text"`, or when older editions reject it. [C-string literals](c-string-literals.md).

## Default Cargo feature resolver

- Open when a workspace switches resolver through its edition, and features are no longer unified everywhere. [Default Cargo feature resolver: `resolver = "2"`](default-cargo-feature-resolver.md).
- Open when a dependency misses a feature that another package used to turn on, as with `diesel` and `bstr`. [Default Cargo feature resolver: build failures after the change](feature-resolver-build-failures.md).
- Open when finding out why a package is built twice, or who enables one of its features. [Default Cargo feature resolver: exploring features with `cargo tree`](exploring-features-with-cargo-tree.md).

## Disjoint capture in closures

- Open when `|| a.x + 1` borrows only one field, or the migration inserts `let _ = &a;`. [Disjoint capture in closures](disjoint-capture-in-closures.md).
- Open when a value captured by a closure is no longer dropped, or is dropped at another time than before. [Disjoint capture: wild card patterns and drop order](closure-wild-card-patterns-and-drop-order.md).
- Open when a closure with a raw pointer wrapper stops being `Send` and can no longer go to a thread. [Disjoint capture: trait implementations of closures](closure-trait-implementations.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
