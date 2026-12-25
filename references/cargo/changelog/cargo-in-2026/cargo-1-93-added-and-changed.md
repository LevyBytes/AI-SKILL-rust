# Cargo 1.93 (2026-01-22): new features and changes

[344c4567...rust-1.93.0](https://github.com/rust-lang/cargo/compare/344c4567...rust-1.93.0)

## Added

- Enable `CARGO_CFG_DEBUG_ASSERTIONS` environment variable in build scripts based on profile settings.
  [#16160](https://github.com/rust-lang/cargo/pull/16160)
- Add support for completing `--config` values in Bash
  [#16245](https://github.com/rust-lang/cargo/pull/16245)
- cargo-clean: Add `--workspace` flag to clean artifacts of the workspace members.
  [#16263](https://github.com/rust-lang/cargo/pull/16263)
- cargo-tree: Support long forms for `--format` variables
  [#16204](https://github.com/rust-lang/cargo/pull/16204)

## Changed

- ❗️ `cargo publish` no longer keeps `.crate` tarballs as final build artifacts
  even when the `build.build-dir` config is unset.
  [#15915](https://github.com/rust-lang/cargo/pull/15915)
- Migrate more diagnostic formatting to rustc-like style (annotate-snippets style)
  [#16143](https://github.com/rust-lang/cargo/pull/16143)
- Point out when a key belongs to Cargo configuration when seeing an unused field in Cargo manifest.
  [#16256](https://github.com/rust-lang/cargo/pull/16256)
- When failing to update or create lockfile, provide clearer context and suggested
  user actions to help resolve it.
  [#16233](https://github.com/rust-lang/cargo/pull/16233)
  [#16227](https://github.com/rust-lang/cargo/pull/16227)
- Emit helpful error messages when GitHub pull request URLs are used as dependencies
  in the manifest.
  [#16207](https://github.com/rust-lang/cargo/pull/16207)
- Avoid unnecessary artifact directory locking for `check` builds.
  [#16230](https://github.com/rust-lang/cargo/pull/16230)
  [#16299](https://github.com/rust-lang/cargo/pull/16299)
  [#16307](https://github.com/rust-lang/cargo/pull/16307)
  [#16385](https://github.com/rust-lang/cargo/pull/16385)
  [#16386](https://github.com/rust-lang/cargo/pull/16386)
- Refer to commands, not subcommands in CLI help text.
  [#16226](https://github.com/rust-lang/cargo/pull/16226)
- cargo-install: Cargo treated a relative path in `install.root` without a
  trailing slash as relative path to the current working directory. This case
  will now get a deprecation warning. It was an oversight and will be changed
  to config-relative path like other config fields in the future.
  [#16125](https://github.com/rust-lang/cargo/pull/16125)
- cargo-package: Suppress missing metadata warnings for non-crates.io publishable packages
  [#16241](https://github.com/rust-lang/cargo/pull/16241)
- cargo-publish: emit a warning when both `package.publish` and `--index` are specified
  [#16268](https://github.com/rust-lang/cargo/pull/16268)
- cargo-run: in help text, teach how to escape arguments to be forwarded
  literally to an underlying program
  [#16225](https://github.com/rust-lang/cargo/pull/16225)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-193-2026-01-22).
