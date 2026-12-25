# Cargo 1.85 (2025-02-20): new features and changes

[66221abd...rust-1.85.0](https://github.com/rust-lang/cargo/compare/66221abd...rust-1.85.0)

## Added

- 🎉 Cargo now supports the 2024 edition.
  More information is available in the [edition guide](../../../editions/rust-2024/rust-2024-release.md).
  [#14828](https://github.com/rust-lang/cargo/pull/14828)
- cargo-tree: The `--depth` flag now accepts `workspace`,
  which shows only dependencies that are members of the current workspace.
  [#14928](https://github.com/rust-lang/cargo/pull/14928)
- Build scripts now receive a new environment variable, `CARGO_CFG_FEATURE`,
  which contains each activated feature of the package being built.
  [#14902](https://github.com/rust-lang/cargo/pull/14902)
- perf: Dependency resolution is now faster due to a more efficient hash for `ActivationsKey`
  [#14915](https://github.com/rust-lang/cargo/pull/14915)

## Changed

- ❗️ cargo-rustc: Trailing flags now have higher precedence.
  This behavior was nightly-only since 1.83 and is now stabilized.
  [#14900](https://github.com/rust-lang/cargo/pull/14900)
- ❗️ Cargo now uses a cross-platform hash algorithm from `rustc-stable-hash`.
  As a result, the hash part of paths to dependency caches
  (e.g., `$CARGO_HOME/registry/index/index.crates.io-<hash>`) will change.
  This will trigger re-downloads of registry indices and `.crate` tarballs,
  as well as re-cloning of Git dependencies.
  [#14917](https://github.com/rust-lang/cargo/pull/14917)
- Added a future-incompatibility warning for keywords in `cfg`s in Cargo.toml
  and Cargo configuration. `cfg`s with keywords like `cfg(true)` and `cfg(false)`
  were incorrectly accepted. For backward compatibility, support for raw
  identifiers has been introduced; for example, use `cfg(r#true)` instead.
  [#14671](https://github.com/rust-lang/cargo/pull/14671)
- Dependency resolution now provides richer error messages explaining why some versions were rejected, unmatched, or invalid.
  [#14897](https://github.com/rust-lang/cargo/pull/14897)
  [#14921](https://github.com/rust-lang/cargo/pull/14921)
  [#14923](https://github.com/rust-lang/cargo/pull/14923)
  [#14927](https://github.com/rust-lang/cargo/pull/14927)
- cargo-doc: improve the error message when `--open`ing a doc while no doc generated.
  [#14969](https://github.com/rust-lang/cargo/pull/14969)
- cargo-package: warn if symlinks checked out as plain text files
  [#14994](https://github.com/rust-lang/cargo/pull/14994)
- cargo-package: Shows dirty file paths relative to the Git working directory.
  [#14968](https://github.com/rust-lang/cargo/pull/14968)
  [#14970](https://github.com/rust-lang/cargo/pull/14970)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-185-2025-02-20).
