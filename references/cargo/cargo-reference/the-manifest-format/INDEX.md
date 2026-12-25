# The manifest format

- Open when looking for which table or key of `Cargo.toml` does something, including where `[dependencies]` and `[profile.*]` are described. [The manifest format: list of all sections and fields](all-sections-and-fields.md).
- Open when checking which characters a package name may have, or when `version` can be left out. [The `[package]` section: `name`, `version` and the deprecated `authors`](name-version-and-authors.md).
- Open when setting which language edition the package's targets use, and what applies when the key is missing. [The `edition` field](edition-field.md).
- Open when setting `package.rust-version` or deciding on an MSRV policy. [Rust version: the minimum supported toolchain](rust-version/INDEX.md).
- Open when a package has several libraries, binaries, examples, tests or benchmarks to declare, or a field of `[lib]` or `[[bin]]` is unclear. [Cargo targets](cargo-targets/INDEX.md).
- Open when preparing how a crate appears and is found on crates.io, or checking how many keywords and categories are allowed. [The `description`, `readme`, `keywords` and `categories` fields](description-readme-keywords-and-categories.md).
- Open when deciding which URLs to publish with a crate and which of them to leave out. [The `documentation`, `homepage` and `repository` fields](documentation-homepage-and-repository.md).
- Open when writing an SPDX expression such as `MIT OR Apache-2.0`, or pointing to a nonstandard license text. [The `license` and `license-file` fields](license-and-license-file.md).
- Open when a package has to name the root `Cargo.toml` that it belongs to. [The `workspace` field: a member outside the workspace root's directory](workspace-field.md).
- Open when a build script has another file name or should be disabled, or when declaring a native library. [The `build` and `links` fields](build-and-links.md).
- Open when a published crate contains too many files or misses some, and gitignore-style patterns should select them. [The `exclude` and `include` fields: files in the published package](exclude-and-include.md).
- Open when a private package must never be uploaded, or only to named registries. [The `publish` field: limiting or preventing upload to a registry](publish-field.md).
- Open when a tool stores its own configuration in `Cargo.toml` and Cargo should not warn about unused keys. [The `metadata` table of a package: settings for external tools](metadata-table.md).
- Open when plain `cargo run` should start one particular program of a package that has several. [The `default-run` field: which binary `cargo run` starts](default-run.md).
- Open when setting `rust`, `clippy` or `cargo` lint levels for a whole package, with `priority` for groups. [The `[lints]` section](lints-section.md).
- Open when a library wants to suggest compile settings that a build may ignore. [The `[hints]` section](hints-section.md).
- Open when setting a maintenance status, or asking why badges no longer appear on crates.io. [The `[badges]` section](badges-section.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
