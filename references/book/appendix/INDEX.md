# Appendix

The following sections contain reference material you may find useful in your
Rust journey.

- Open when a name is rejected as reserved, or asking what a keyword does. [Appendix A: Keywords](keywords.md).
- Open when a function from an older edition is named like a keyword, such as `match`. [Raw Identifiers with `r#`](raw-identifiers.md).
- Open when an operator needs its meaning, an example and the trait that overloads it. [Appendix B: Operators and Symbols: Operators](operators.md).
- Open when meeting `'ident`, `::`, `<...>`, `'_` or `?Sized` in code. [Non-operator Symbols: stand-alone symbols, paths, generics and trait bounds](symbols-for-paths-generics-and-trait-bounds.md).
- Open when meeting `#[meta]`, `$ident`, `//!`, `(expr,)` or `[expr; len]` in code. [Macro, comment and bracket symbols](macro-comment-and-bracket-symbols.md).
- Open when asking which standard traits `#[derive]` supports and why `Display` is not one. [Appendix C: Derivable Traits](what-derive-can-implement.md).
- Open when `{:?}` or `assert_eq!` requires a trait on your type. [`Debug` for Programmer Output](debug-for-programmer-output.md).
- Open when `==` or a hash map key requires a derive, or asking why floats lack `Eq`. [`PartialEq` and `Eq` for Equality Comparisons](partial-eq-and-eq-for-equality-comparisons.md).
- Open when sorting or `<` requires a derive, and asking in which order fields and variants are compared. [`PartialOrd` and `Ord` for Ordering Comparisons](partial-ord-and-ord-for-ordering-comparisons.md).
- Open when deciding whether a type may be copied implicitly or only by an explicit call. [`Clone` and `Copy` for Duplicating Values](clone-and-copy-for-duplicating-values.md).
- Open when a type should serve as a `HashMap` key. [`Hash` for Mapping a Value to a Value of Fixed Size](hash-for-mapping-a-value-to-a-value-of-fixed.md).
- Open when writing `..Default::default()` or `unwrap_or_default`. [`Default` for Default Values](default-for-default-values.md).
- Open when code should follow the community style through `cargo fmt`. [Appendix D: Useful Development Tools: Automatic Formatting with `rustfmt`](automatic-formatting-with-rustfmt.md).
- Open when compiler warnings should be corrected automatically, or a project moves to a new edition. [Fix Your Code with `rustfix` and `cargo fix`](fix-your-code-with-rustfix.md).
- Open when common mistakes, such as a rough value of pi, should be reported by `cargo clippy`. [More Lints with Clippy](more-lints-with-clippy.md).
- Open when an editor should offer completion, jump to definition and inline errors. [IDE Integration Using `rust-analyzer`](ide-integration-using-rust-analyzer.md).
- Open when asking what `edition = "2024"` changes and whether crates of different editions work together. [Appendix E: Editions](editions.md).
- Open when wanting this text in another language. [Appendix F: Translations of the Book](translations-of-the-book.md).
- Open when asking what stable Rust promises and how long a release is supported. [Appendix G: How Rust Is Made: Stability Without Stagnation and Maintenance Time](stability-without-stagnation.md).
- Open when asking how a change travels from nightly through beta to stable every six weeks. [Choo, Choo! Release Channels and Riding the Trains](choo-choo-release-channels-and-riding-the-trains.md).
- Open when asking why a feature under development works on nightly but not on beta or stable. [Unstable Features behind feature flags](unstable-features.md).
- Open when installing a second toolchain, or using it in one project only with `rustup override`. [`rustup` and the Role of Rust Nightly](rustup-and-the-role-of-rust-nightly.md).
- Open when proposing a language change or asking who decides on one. [The RFC Process and Teams](the-rfc-process-and-teams.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).

Source: [`appendix-00`](https://doc.rust-lang.org/1.100.1/book/appendix-00.html).
