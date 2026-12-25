# Editions

- Open when checking the edition of a session or span in compiler code, or adding a variant to the `Edition` enum. [Editions: definition, new editions and unstable ones](edition-definition.md).
- Open when a token or keyword is treated differently per edition, or a macro crosses from one edition to another. [Edition parsing: keywords and edition hygiene](edition-parsing.md).
- Open when `cargo fix --edition` must rewrite code so that it compiles in both editions. [Lints: migration lints and the retired idiom lints](migration-lints.md).
- Open when a lint should become `Warn` or stronger only from one edition on. [Edition-specific lints with `@edition`](edition-specific-lints.md).
- Open when a migration lint for an unfinished edition should not fire for ordinary users yet. [Lints and stability: `@feature_gate` for edition work](lints-and-stability.md).
- Open when adding an item to an edition's prelude or making a method behave differently by edition. [Standard library changes: preludes, special behavior and the library's own edition](standard-library-changes.md).
- Open when updating `LATEST_STABLE_EDITION`, documents and tests once the edition team has agreed. [Stabilizing an edition](stabilizing-an-edition.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
