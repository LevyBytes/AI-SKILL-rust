# Lint configuration options

- Open when using this list for the first time and asking how an option's description, default, example and affected lints are laid out. [Lint configuration options: what each entry shows](reading-an-option-entry.md).
- Open when Clippy should leave exported items alone, compare inherent `impl` blocks per file, module or crate, or treat public fields that start with an underscore differently. [Options about public items: `avoid-breaking-exported-api`, `inherent-impl-lint-scope` and `pub-underscore-fields-behavior`](public-api-and-item-scope-options.md).
- Open when asking which lints respect the minimum Rust version, or where its default from `rust-version` comes from. [`msrv`: the affected lints](msrv.md).
- Open when a project should ban certain paths, with a reason and a suggested replacement in the message. [`disallowed-methods`, `disallowed-types`, `disallowed-macros` and `disallowed-fields`](disallowed-methods-types-macros-and-fields.md).
- Open when a lint should not apply to test code or to code evaluated at compile time. [Exemptions in tests and constants](exemptions-in-tests-and-constants/INDEX.md).
- Open when a lint reports a function, type, array, error or argument as too large or too complex and its limit should change. [Size and complexity limits](size-and-complexity-limits/INDEX.md).
- Open when a lint objects to the name of an item, field, variant, parameter or variable. [Naming options](naming/INDEX.md).
- Open when a lint objects to a `use` statement or to a path written in full. [Path and import options](paths-and-imports/INDEX.md).
- Open when a lint checks doc comments or `SAFETY` comments and its scope should change. [Documentation and comment options](documentation-and-comments/INDEX.md).
- Open when a lint enforces how code is written or ordered and its rule should be adjusted. [Code style options](code-style/INDEX.md).
- Open when overflow warnings should skip certain types and operators, or a remainder may be compared with zero. [Arithmetic options: `arithmetic-side-effects-allowed`, its `-binary` and `-unary` forms and `allow-comparison-to-zero`](arithmetic-and-comparison-to-zero-options.md).
- Open when the lints on hidden files, on several versions of one dependency or on missing package metadata need exceptions. [Package options: `allowed-dotfiles`, `allowed-duplicate-crates` and `cargo-ignore-publish`](package-and-dotfile-options.md).
- Open when naming types that must not live across an `await`, types to treat as free of interior mutability, or deciding how raw pointers and unsafe macros are judged. [Options about threads, `await` and unsafe code: `await-holding-invalid-types`, `enable-raw-pointer-heuristic-for-send`, `ignore-interior-mutability` and `warn-unsafe-macro-metavars-in-private-macros`](send-await-mutability-and-unsafe-macro-options.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
