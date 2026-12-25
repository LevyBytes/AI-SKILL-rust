# Testing a lint

- Open when asking how Clippy's output is compared with a `.stderr` file and why cases come before the logic. [Testing first: why lints start with cases, and what a UI test is](test-driven-lints-and-ui-tests.md).
- Open when listing code that should and should not trigger, and marking expected lines with `//~`. [Writing the test cases for a lint](write-test-cases.md).
- Open when a run of `cargo uitest` reports failures and the `.stderr` file has to be created or refreshed. [Reading UI test output and saving it with `cargo bless`](test-output-and-cargo-bless.md).
- Open when a lint reads `clippy.toml` and its behavior under a certain value should be checked. [Testing a lint's configuration in `tests/ui-toml`](toml-tests.md).
- Open when a lint inspects `Cargo.toml` and its cases live under `tests/ui-cargo`. [Testing Cargo lints with `pass` and `fail` projects](cargo-lint-tests.md).
- Open when a lint uses `span_lint_and_sugg`, or a file needs `//@no-rustfix` because a suggestion does not compile. [Testing suggestions with rustfix](rustfix-tests.md).
- Open when `println!` output makes the suite hard to read and a single example would do. [Running the local Clippy on one file](testing-manually.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
