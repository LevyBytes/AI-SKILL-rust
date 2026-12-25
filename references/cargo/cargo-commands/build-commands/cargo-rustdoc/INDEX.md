# `cargo rustdoc` command

- Open when giving `cargo rustdoc` an option that means the same for other commands, such as `--manifest-path`, `--ignore-rust-version`, `--locked` and `--offline`. [Options shared by Cargo commands](../../shared-options/INDEX.md).
- Open when passing flags such as custom CSS to the documentation tool for one target, instead of to every crate through `RUSTDOCFLAGS`. [`cargo rustdoc` command: synopsis, description and examples](cargo-rustdoc-description.md).
- Open when the result should appear in a browser, chosen through `BROWSER` or `doc.browser`. [`cargo rustdoc`: documentation options with `--open`](cargo-rustdoc-documentation-options.md).
- Open when the extra flags are meant for one library, binary, example, test or benchmark, or for a different workspace member. [`cargo rustdoc`: choosing the package and target with `-p`, `--lib`, `--bin`, `--example`, `--test` and `--bench`](cargo-rustdoc-package-and-target-selection.md).
- Open when cross-compiling to another architecture, choosing optimized or custom settings, building the rest after one crate fails, or producing rustdoc JSON on nightly with `cargo rustdoc`. [`cargo rustdoc`: compilation options `--target`, `--release`, `--profile`, `--keep-going` and `--output-format`](cargo-rustdoc-compilation-options.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
