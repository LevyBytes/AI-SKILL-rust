# Configuring Clippy

- Open when a configuration file is ignored, `CLIPPY_CONF_DIR` is involved, or a default list should be extended with `".."`. [`clippy.toml`: where Clippy finds it and how values are set](clippy-toml-file.md).
- Open when choosing where a project records its lint levels, or combining groups with exceptions for single lints. [Allowing and denying lints: attributes, flags and `[lints.clippy]` in `Cargo.toml`](allowing-and-denying-lints.md).
- Open when Clippy suggests features newer than the project supports, and `msrv` or `#![clippy::msrv]` should stop it. [Specifying the minimum supported Rust version for Clippy](minimum-supported-rust-version.md).
- Open when Clippy should not evaluate a section at all, such as a huge generated file, and `#[allow(clippy::all)]` is not enough. [Excluding code from Clippy with `cfg(clippy)`](excluding-code-with-cfg-clippy.md).
- Open when looking up one `clippy.toml` option: its default, what it changes and which lints read it. [Lint configuration options](lint-configuration/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
