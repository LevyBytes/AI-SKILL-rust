# Cargo 1.82 (2024-10-17): new features, changes and fixes

[a2b58c3d...rust-1.82.0](https://github.com/rust-lang/cargo/compare/a2b58c3d...rust-1.82.0)

## Added

- 🎉 Added `cargo info` command for displaying information about a package.
  [docs](../../cargo-commands/manifest-commands/cargo-info-command.md)
  [#14141](https://github.com/rust-lang/cargo/pull/14141)
  [#14418](https://github.com/rust-lang/cargo/pull/14418)
  [#14430](https://github.com/rust-lang/cargo/pull/14430)

## Changed

- ❗️ Doctest respects Cargo's color options by passing `--color` to rustdoc invocations.
  [#14425](https://github.com/rust-lang/cargo/pull/14425)
- Improved error message for missing both `[package]` and `[workspace]` in Cargo.toml.
  [#14261](https://github.com/rust-lang/cargo/pull/14261)
- Enumerate all possible values of `profile.*.debug` for the error message.
  [#14413](https://github.com/rust-lang/cargo/pull/14413)

## Fixed

- Use longhand gitoxide path-spec patterns. Previously the implementation used
  shorthand pathspecs, which could produce invalid syntax, for example, if the
  path to the manifest file contained a leading `_` underscore
  [#14380](https://github.com/rust-lang/cargo/pull/14380)
- cargo-package: fix failures on bare commit git repo.
  [#14359](https://github.com/rust-lang/cargo/pull/14359)
- cargo-publish: Don't strip non-dev features for renamed dependencies from the
  HTTP JSON body sent to the registry.
  The bug only affected third-party registries.
  [#14325](https://github.com/rust-lang/cargo/pull/14325)
  [#14327](https://github.com/rust-lang/cargo/pull/14327)
- cargo-vendor: don't copy source files of excluded Cargo targets when vendoring.
  [#14367](https://github.com/rust-lang/cargo/pull/14367)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-182-2024-10-17).
