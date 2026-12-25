# `cargo fix` command

- Open when giving `cargo fix` an option that means the same for other commands, such as `--manifest-path`, `--ignore-rust-version`, `--locked` and `--offline`. [Options shared by Cargo commands](../../shared-options/INDEX.md).
- Open when applying the compiler's own suggestions to source code, or moving a package to the next edition one feature set and platform at a time. [`cargo fix` command: synopsis and description](cargo-fix-description.md).
- Open when migrating code, or when the command refuses to run because of uncommitted changes, a missing repository or compiler errors. [`cargo fix`: fix options `--edition`, `--edition-idioms`, `--broken-code`, `--allow-no-vcs`, `--allow-dirty` and `--allow-staged`](cargo-fix-edition-and-dirty-tree-options.md).
- Open when `cargo fix` should cover one workspace member, only the library, one program, one example or one integration test, or when asking what it fixes by default. [`cargo fix`: choosing packages and targets with `-p`, `--workspace`, `--lib`, `--bin`, `--example`, `--test`, `--bench` and `--all-targets`](cargo-fix-package-and-target-selection.md).
- Open when applying fixes to code for another architecture or to test code through the `test` profile or building the rest after one crate fails with `cargo fix`. [`cargo fix`: compilation options `--target`, `--release`, `--profile` and `--keep-going`](cargo-fix-compilation-options.md).
- Open when copying a command line for ordinary suggestions, an edition migration or edition idioms, or handling the return code. [`cargo fix`: examples and exit status](cargo-fix-examples.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
