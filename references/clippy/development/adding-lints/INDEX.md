# Adding a lint, step by step

- Open when starting a lint from scratch and wanting the list of everything it needs. [Adding a new lint: the steps in order](steps-for-a-new-lint.md).
- Open when choosing between a standalone lint and one that belongs to a type, and finding the files the command creates. [Creating a lint's files with `cargo dev new_lint`](creating-the-lint-files.md).
- Open when writing test cases with `//~^` markers, generating `.stderr` files, or testing against a `Cargo.toml`. [UI tests for a new lint, and tests for Cargo lints](ui-tests.md).
- Open when the lint offers a machine-applicable suggestion and the corrected code has to be checked. [Rustfix tests and the `.fixed` file](rustfix-tests.md).
- Open when the test suite's output is unreadable, or a local build should run on one file or an existing project. [Trying a lint by hand with `cargo dev lint`](testing-manually.md).
- Open when filling in the generated `declare_clippy_lint!` block of the example. [The lint declaration: documentation, version, name, group and description](lint-declaration.md).
- Open when a hand-written lint never runs, or `early_lint_methods!` needs an entry. [Registering the lint pass in `clippy_lints/src/lib.rs`](lint-registration.md).
- Open when asking when `--pass=early` is right and what `cargo dev new_lint` picks by default. [Choosing the pass for the example lint: early or late](choosing-a-lint-pass.md).
- Open when wiring up `span_lint_and_help` for the first time and wording its message. [Emitting the example lint from `check_fn`](emitting-a-lint.md).
- Open when the lint fires everywhere and should only match functions with a certain name. [Adding the lint's logic](adding-the-lint-logic.md).
- Open when a suggestion uses a newer language or library feature and must respect the user's `msrv`, including its tests. [Giving a lint a minimum supported Rust version](minimum-supported-rust-version.md).
- Open when it is unclear how rustc represents the code to match, and generated matching code or a printed HIR would help. [Seeing what a lint sees: `#[clippy::author]`, `#[clippy::dump]` and `dbg!`](inspecting-code-while-writing-a-lint.md).
- Open when writing the `What it does`, `Why is this bad?` and `Example` sections shown in the public list. [Documenting the lint](documenting-the-lint.md).
- Open when the lint works and its naming, committed `.stderr` files, tests and formatting need a last look. [Before the pull request: `cargo dev fmt` and the checklist](pull-request-checklist.md).
- Open when a new lint suggests the opposite of an existing one, as `implicit_return` and `needless_return` do. [Categories for lints that contradict each other](categories-for-conflicting-lints.md).
- Open when a threshold or exception list should be read from `clippy.toml` through `clippy_config`. [Adding configuration to a lint](adding-configuration-to-a-lint.md).
- Open when looking for the API pages of `clippy_utils`, `Span`, `Applicability` or `TyKind`. [Links to the utilities and compiler types every lint uses](cheat-sheet.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
