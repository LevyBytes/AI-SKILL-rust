# Cargo 1.87 (2025-05-15): fixes

## Fixed

- Do not pass cdylib link args from `cargo::rustc-link-arg-cdylib` to tests.
  [#15317](https://github.com/rust-lang/cargo/pull/15317)
  [#15326](https://github.com/rust-lang/cargo/pull/15326)
- Don't use `$CARGO_BUILD_TARGET` in `cargo metadata`.
  [#15271](https://github.com/rust-lang/cargo/pull/15271)
- Allow `term.progress.when` to have default values. `CARGO_TERM_PROGRESS_WIDTH`
  can now be correctly set even when other settings are missing.
  [#15287](https://github.com/rust-lang/cargo/pull/15287)
- Fix the `CARGO` environment variable setting for external subcommands
  pointing to the wrong Cargo binary path . Note that the environment variable
  is never designed as a general Cargo wrapper.
  [#15208](https://github.com/rust-lang/cargo/pull/15208)
- Fix some issues with future-incompat report generation.
  [#15345](https://github.com/rust-lang/cargo/pull/15345)
- Respect `--frozen` everywhere `--offline` or `--locked` is accepted.
  [#15263](https://github.com/rust-lang/cargo/pull/15263)
- cargo-package: report also the VCS status of the workspace manifest if dirty.
  [#15276](https://github.com/rust-lang/cargo/pull/15276)
  [#15341](https://github.com/rust-lang/cargo/pull/15341)
- cargo-publish: Fix man page with malformed `{{#options}}` block
  [#15191](https://github.com/rust-lang/cargo/pull/15191)
- cargo-run: Disambiguate bins from different packages that share a name.
  [#15298](https://github.com/rust-lang/cargo/pull/15298)
- cargo-rustc: de-duplicate crate types.
  [#15314](https://github.com/rust-lang/cargo/pull/15314)
- cargo-vendor: dont remove non-cached sources.
  [#15260](https://github.com/rust-lang/cargo/pull/15260)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#fixed).
