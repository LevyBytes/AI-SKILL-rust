# Unstable: output, reports and build information

- Open when nightly Cargo should copy final artifacts to a directory, print paths relative to another one, give an executable a file name of its own, or build only proc macros and build scripts. [Unstable Cargo features for where results go: `--artifact-dir`, `-Z root-dir`, `different-binary-name` and `--compile-time-deps`](artifact-paths-and-names.md).
- Open when another program needs the dependencies compiled into an artifact, Cargo's build plan as JSON, the compiler's target settings or the configuration in effect. [Unstable Cargo features that hand build data to tools: `sbom`, `--unit-graph`, `cargo rustc --print` and `cargo config get`](build-data-for-other-tools.md).
- Open when nightly Cargo should record metrics of past builds, split a timing report by compilation stage, list package contents as JSON or draw errors with Unicode. [Unstable Cargo reports: build analysis, `-Z section-timings`, `cargo package --message-format` and `rustc-unicode`](build-analysis-timings-and-messages.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
