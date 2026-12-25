# Cargo 1.97 (2026-07-09): new features, changes and fixes

[eb94155a...rust-1.97.0](https://github.com/rust-lang/cargo/compare/eb94155a...rust-1.97.0)

## Added

- 🎉 Stabilize `build.warnings` config.
  This controls how lint warnings from local packages are treated.
  Useful for enforcing a warning-free build in CI, replacing `-Dwarnings`.
  [docs](../../cargo-reference/configuration/compiler-settings/build-warnings.md)
  [#16796](https://github.com/rust-lang/cargo/pull/16796)
  [#16961](https://github.com/rust-lang/cargo/pull/16961)
- 🎉 Stabilize `resolver.lockfile-path` config.
  This allows specifying the path to the lockfile to use when resolving dependencies.
  Useful when working with read-only source directories.
  [docs](../../cargo-reference/configuration/resolver.md#resolverlockfile-path)
  [#16694](https://github.com/rust-lang/cargo/pull/16694)
- Add `-m` shorthand for `--manifest-path`
  [#16858](https://github.com/rust-lang/cargo/pull/16858)
  [#16888](https://github.com/rust-lang/cargo/pull/16888)

## Changed

- Suggest `fmt` when user types `cargo rustfmt`.
  [#16985](https://github.com/rust-lang/cargo/pull/16985)
- Add `$comment` to `.cargo-checksum.json` to clarify this file is not a security mechanism.
  [#16967](https://github.com/rust-lang/cargo/pull/16967)
- Improved error message for mistyped `-p` to suggest similar workspace member names
  [#16844](https://github.com/rust-lang/cargo/pull/16844)
- cargo-clean: Error when `--target-dir` doesn't look like a Cargo target directory.
  This prevents accidental deletion of non-target directories.
  [#16712](https://github.com/rust-lang/cargo/pull/16712)
  [#16878](https://github.com/rust-lang/cargo/pull/16878)

## Fixed

- Fix `[env]` relative paths being resolved against the wrong config file
  when merged via `include`.
  [#16957](https://github.com/rust-lang/cargo/pull/16957)
- Normalize `..` in included config paths so relative paths resolve correctly.
  [#16964](https://github.com/rust-lang/cargo/pull/16964)
- cargo-clean: do not error if explicitly specified target-dir does not exist
  [#16934](https://github.com/rust-lang/cargo/pull/16934)
- cargo-clean: respect `build.target` config
  [#16988](https://github.com/rust-lang/cargo/pull/16988)
- cargo-help: add `.1` extension to man page temp file,
  so platforms like NetBSD recognize it as a man page.
  [#16917](https://github.com/rust-lang/cargo/pull/16917)
- cargo-publish: Fixed workspace publish failing with a false deadlock error
  while packages were still waiting for registry confirmation.
  This was a regression in 1.96.
  [#17094](https://github.com/rust-lang/cargo/pull/17094)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-197-2026-07-09).
