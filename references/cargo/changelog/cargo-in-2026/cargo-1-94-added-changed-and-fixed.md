# Cargo 1.94 (2026-03-05): new features, changes and fixes

[2c283a9a...rust-1.94.0](https://github.com/rust-lang/cargo/compare/2c283a9a...rust-1.94.0)

## Added

- 🎉 Stabilize the config `include` key.
  The top-level `include` config key allows loading additional config files,
  enabling better organization, sharing, and management of Cargo configurations
  across projects and environments.
  [docs](../../cargo-reference/configuration/include-extra-files.md)
  [#16284](https://github.com/rust-lang/cargo/pull/16284)
- 🎉 Stabilize the `pubtime` field in registry index.
  This records when a crate version was published and enables time-based dependency resolution in the future.
  Note that crates.io will gradually backfill existing packages when a new version is published.
  Not all crates have `pubtime` yet.
  [#16369](https://github.com/rust-lang/cargo/pull/16369)
  [#16372](https://github.com/rust-lang/cargo/pull/16372)
- Cargo now parses [TOML v1.1](https://toml.io/en/v1.1.0) for manifests and configuration files.
  Note that using these features in `Cargo.toml` will raise your development MSRV,
  but the published manifest remains compatible with older parsers.
  [#16415](https://github.com/rust-lang/cargo/pull/16415)
- The timing HTML report now has a new SVG rendering option for a better
  rendering performance with large builds.
  Canvas rendering is still available but will be phased out.
  [#15091](https://github.com/rust-lang/cargo/pull/15091)
- The `CARGO_BIN_EXE_<name>` environment variable is now available at runtime not just compile time.
  [#16421](https://github.com/rust-lang/cargo/pull/16421)
- perf: Optimize `cargo clean` with multiple `--package` specifiers.
  [#16264](https://github.com/rust-lang/cargo/pull/16264)
- perf: Optimize `cargo locate-project --workspace` by avoiding full workspace
  loading when only the workspace root path is needed.
  [#16423](https://github.com/rust-lang/cargo/pull/16423)

## Changed

- Improve error message when Cargo build target source files are missing.
  [#16338](https://github.com/rust-lang/cargo/pull/16338)
- Improve error message for missing dependencies using rustc diagnostic style.
  [#16500](https://github.com/rust-lang/cargo/pull/16500)
- Display where the patch was defined in patch-related error messages.
  [#16407](https://github.com/rust-lang/cargo/pull/16407)
- List all available features when the requested feature has no close match.
  [#16445](https://github.com/rust-lang/cargo/pull/16445)
- Display lockfile path in very verbose mode `-vv`) when waiting on a file lock.
  [#16491](https://github.com/rust-lang/cargo/pull/16491)
- cargo-new: Improve quality of package name error messages.
  [#16398](https://github.com/rust-lang/cargo/pull/16398)

## Fixed

- Don't read config file twice when `$CARGO_HOME` is a symlinked directory.
  [#16325](https://github.com/rust-lang/cargo/pull/16325)
- cargo-info: default to inspecting local package when no registry is explicitly specified.
  [#16358](https://github.com/rust-lang/cargo/pull/16358)
- cargo-info: resolve underscore vs hyphen mismatch in schema lookup.
  [#16455](https://github.com/rust-lang/cargo/pull/16455)
- cargo-package: skip registry verification when using `--list`.
  [#16341](https://github.com/rust-lang/cargo/pull/16341)
- cargo-package: detect dirty files when run from workspace member directory.
  [#16479](https://github.com/rust-lang/cargo/pull/16479)
- cargo-vendor: recursively filter `.gitattributes` and `.gitignores` in subdirectories.
  Previously only top-level Git files were filtered,
  causing checksum failures when vendored code is committed to a Git repository.
  [#16439](https://github.com/rust-lang/cargo/pull/16439)
- cargo-vendor: unpack from local-registry cache path correctly.
  [#16435](https://github.com/rust-lang/cargo/pull/16435)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-194-2026-03-05).
