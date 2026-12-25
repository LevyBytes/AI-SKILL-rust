# SemVer: toolchain, Cargo features and dependencies

- Open when a release stops working without the standard library or needs a newer operating system. [Requirements on the environment: switching from `no_std` support to requiring `std`, and changing the platform](no-std-and-platform-requirements.md).
- Open when raising the MSRV and choosing between a minor and a major release. [Possibly-breaking: changing the minimum version of Rust required](minimum-rust-version.md).
- Open when a change such as `#[deprecated]` or `#[must_use]` causes warnings in crates that depend on yours. [Minor: introducing new lints](introducing-new-lints.md).
- Open when the `[features]` table changes between two releases. [Cargo features: adding one is minor, removing one or shrinking its list is major](adding-and-removing-cargo-features.md).
- Open when an optional crate is dropped whose implicit feature users may have enabled, and `dep:` or an empty feature could avoid the break. [Possibly-breaking: removing an optional dependency](removing-an-optional-dependency.md).
- Open when a release pulls in another crate or enables more of an existing one. [Minor: adding dependencies and changing dependency features](adding-dependencies-and-their-features.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
