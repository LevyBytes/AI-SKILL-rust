# Cargo 1.86 (2025-04-03): changes and fixes

[d73d2caf...rust-1.86.0](https://github.com/rust-lang/cargo/compare/d73d2caf...rust-1.86.0)

## Changed

- ❗️ When merging, replace rather than combine configuration keys that refer
  to a program path and its arguments.
  [#15066](https://github.com/rust-lang/cargo/pull/15066)
  These keys include:
  - `registry.credential-provider`
  - `registries.*.credential-provider`
  - `target.*.runner`
  - `host.runner`
  - `credential-alias.*`
  - `doc.browser`
- ❗️ Error if both `--package` and `--workspace` are passed but the requested
  package is missing. This was previously silently ignored, which was considered
  a bug since missing packages should be reported.
  [#15071](https://github.com/rust-lang/cargo/pull/15071)
- Added warning when failing to update index cache.
  [#15014](https://github.com/rust-lang/cargo/pull/15014)
- Don't use "did you mean" in errors. Be upfront about what the suggestion is.
  [#15138](https://github.com/rust-lang/cargo/pull/15138)
- Provide a better error message for invalid SSH URLs in dependency sources.
  [#15185](https://github.com/rust-lang/cargo/pull/15185)
- Suggest similar feature names when the package doesn't have given features.
  [#15133](https://github.com/rust-lang/cargo/pull/15133)
- Print globs when workspace members can't be found.
  [#15093](https://github.com/rust-lang/cargo/pull/15093)
- cargo-fix: Make `--allow-dirty` imply `--allow-staged`
  [#15013](https://github.com/rust-lang/cargo/pull/15013)
- cargo-login: hide the `token` argument from CLI help for the preparation of deprecation.
  [#15057](https://github.com/rust-lang/cargo/pull/15057)
- cargo-login: Don't suggest `cargo login` when using incompatible credential providers.
  [#15124](https://github.com/rust-lang/cargo/pull/15124)
- cargo-package: improve the performance of VCS status check by matching certain
  path prefixes with pathspec.
  [#14997](https://github.com/rust-lang/cargo/pull/14997)

## Fixed

- The `rerun-if-env-changed` build script instruction can now correctly detect
  changes in the `[env]` configuration table.
  [#14756](https://github.com/rust-lang/cargo/pull/14756)
- Force emitting warnings as warnings when learning Rust target info for an unsupported crate type.
  [#15036](https://github.com/rust-lang/cargo/pull/15036)
- cargo-package: Verify the VCS status of symlinks
  when they point to paths outside the current package root.
  [#14981](https://github.com/rust-lang/cargo/pull/14981)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-186-2025-04-03).
