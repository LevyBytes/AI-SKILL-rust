# Cargo 1.83 (2024-11-28): new features and changes

[8f40fc59...rust-1.83.0](https://github.com/rust-lang/cargo/compare/8f40fc59...rust-1.83.0)

## Added

- `--timings` HTML output can now auto-switch between light and dark color
  schemes based on browser preference.
  [#14588](https://github.com/rust-lang/cargo/pull/14588)
- Introduced a new `CARGO_MANIFEST_PATH` environment variable,
  similar to `CARGO_MANIFEST_DIR` but pointing directly to the manifest file.
  [#14404](https://github.com/rust-lang/cargo/pull/14404)
- manifest: Added `package.autolib`, allowing `[lib]` auto-discovery to be disabled.
  [#14591](https://github.com/rust-lang/cargo/pull/14591)

## Changed

- ❗️ Lockfile format v4 is now the default for creating/updating a lockfile.
  Rust toolchains 1.78+ support lockfile v4.
  For compatibility with earlier MSRV,
  consider setting the `package.rust-version` to 1.82 or earlier.
  [#14595](https://github.com/rust-lang/cargo/pull/14595)
- ❗️ cargo-package: When using the `--package` flag, only the specified
  packages are packaged. Previously, the package in the current working
  directory was automatically selected for packaging.
  [#14488](https://github.com/rust-lang/cargo/pull/14488)
- cargo-publish: Now fails fast if the package version is already published.
  [#14448](https://github.com/rust-lang/cargo/pull/14448)
- Improved error messages for missing features.
  [#14436](https://github.com/rust-lang/cargo/pull/14436)
- Log details of `rustc` invocation failure if no errors are seen
  [#14453](https://github.com/rust-lang/cargo/pull/14453)
- Uplifted `windows-gnullvm` import libraries, aligning them with `windows-gnu`.
  [#14451](https://github.com/rust-lang/cargo/pull/14451)
- Suggest `cargo info` command in the `cargo search` result
  [#14537](https://github.com/rust-lang/cargo/pull/14537)
- Enhanced dependency update status messages, now displaying updates
  (compatible, incompatible, direct-dep) in different colors,
  along with messages and MSRVs.
  [#14440](https://github.com/rust-lang/cargo/pull/14440)
  [#14457](https://github.com/rust-lang/cargo/pull/14457)
  [#14459](https://github.com/rust-lang/cargo/pull/14459)
  [#14461](https://github.com/rust-lang/cargo/pull/14461)
  [#14471](https://github.com/rust-lang/cargo/pull/14471)
  [#14568](https://github.com/rust-lang/cargo/pull/14568)
- The `Locking` status message no longer displays workspace members.
  [#14445](https://github.com/rust-lang/cargo/pull/14445)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-183-2024-11-28).
