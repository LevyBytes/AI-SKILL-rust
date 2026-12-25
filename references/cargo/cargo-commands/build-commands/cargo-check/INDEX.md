# `cargo check` command

- Open when giving `cargo check` an option that means the same for other commands, such as `--manifest-path`, `--ignore-rust-version`, `--locked` and `--offline`. [Options shared by Cargo commands](../../shared-options/INDEX.md).
- Open when looking for compile errors without producing a binary, or explaining why some errors only show up in a full build. [`cargo check` command: synopsis, description and examples](cargo-check-description.md).
- Open when `cargo check` should cover one workspace member, only the library, one program, one example or one integration test, or when asking what it checks by default. [`cargo check`: choosing packages and targets with `-p`, `--workspace`, `--lib`, `--bin`, `--example`, `--test`, `--bench` and `--all-targets`](cargo-check-package-and-target-selection.md).
- Open when cross-checking another architecture, covering test code through the `test` profile, building the rest after one crate fails, or asking for a report on code that later compilers reject with `cargo check`. [`cargo check`: compilation options `--target`, `--release`, `--profile`, `--keep-going` and `--future-incompat-report`](cargo-check-compilation-options.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
