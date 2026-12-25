# `cargo rustc` command

- Open when giving `cargo rustc` an option that means the same for other commands, such as `--manifest-path`, `--ignore-rust-version`, `--locked` and `--offline`. [Options shared by Cargo commands](../../shared-options/INDEX.md).
- Open when passing compiler flags to one final target only, instead of to every crate through `RUSTFLAGS`. [`cargo rustc` command: synopsis, description and examples](cargo-rustc-description.md).
- Open when the extra compiler flags are meant for one library, binary, example, test or benchmark, or for a different workspace member. [`cargo rustc`: choosing the package and target with `-p`, `--lib`, `--bin`, `--example`, `--test` and `--bench`](cargo-rustc-package-and-target-selection.md).
- Open when cross-compiling, building with the `check`, `test` or `bench` profile, overriding the manifest's `crate-type`, building the rest after one crate fails, or asking for a report on code that later compilers reject with `cargo rustc`. [`cargo rustc`: compilation options `--target`, `--release`, `--profile`, `--crate-type`, `--keep-going` and `--future-incompat-report`](cargo-rustc-compilation-options.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
