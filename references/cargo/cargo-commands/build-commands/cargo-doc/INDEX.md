# `cargo doc` command

- Open when giving `cargo doc` an option that means the same for other commands, such as `--manifest-path`, `--ignore-rust-version`, `--locked` and `--offline`. [Options shared by Cargo commands](../../shared-options/INDEX.md).
- Open when generating HTML documentation into `target/doc`, or wondering why files from an earlier run are still there. [`cargo doc` command: synopsis, description and examples](cargo-doc-description.md).
- Open when the result should appear in a browser, leave out dependencies or cover items that are not `pub`. [`cargo doc`: documentation options `--open`, `--no-deps` and `--document-private-items`](cargo-doc-documentation-options.md).
- Open when only some packages or targets need documentation, or when a binary is left out because of `doc = false`, `required-features` or its name. [`cargo doc`: choosing packages and targets with `-p`, `--workspace`, `--lib`, `--bin` and `--example`](cargo-doc-package-and-target-selection.md).
- Open when cross-compiling to another architecture, choosing optimized or custom settings, building the rest after one crate fails, or producing rustdoc JSON on nightly with `cargo doc`. [`cargo doc`: compilation options `--target`, `--release`, `--profile`, `--keep-going` and `--output-format`](cargo-doc-compilation-options.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
