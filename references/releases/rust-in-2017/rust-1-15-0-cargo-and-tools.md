# Rust 1.15.0 (2017-02-02): Cargo and Tooling

## Cargo

* [In this release, Cargo build scripts no longer have access to the `OUT_DIR`
  environment variable at build time via `env!("OUT_DIR")`](https://github.com/rust-lang/cargo/issues/3368). They
  should instead check the variable at runtime with `std::env`. That the value
  was set at build time was a bug, and incorrect when cross-compiling. This
  change is known to cause breakage.
* [Add `--all` flag to `cargo test`](https://github.com/rust-lang/cargo/pull/3221)
* [Compile statically against the MSVC CRT](https://github.com/rust-lang/cargo/pull/3363)
* [Mix feature flags into fingerprint/metadata shorthash](https://github.com/rust-lang/cargo/pull/3102)
* [Link OpenSSL statically on OSX](https://github.com/rust-lang/cargo/pull/3311)
* [Apply new fingerprinting to build dir outputs](https://github.com/rust-lang/cargo/pull/3310)
* [Test for bad path overrides with summaries](https://github.com/rust-lang/cargo/pull/3336)
* [Require `cargo install --vers` to take a semver version](https://github.com/rust-lang/cargo/pull/3338)
* [Fix retrying crate downloads for network errors](https://github.com/rust-lang/cargo/pull/3348)
* [Implement string lookup for `build.rustflags` config key](https://github.com/rust-lang/cargo/pull/3356)
* [Emit more info on --message-format=json](https://github.com/rust-lang/cargo/pull/3319)
* [Assume `build.rs` in the same directory as `Cargo.toml` is a build script](https://github.com/rust-lang/cargo/pull/3361)
* [Don't ignore errors in workspace manifest](https://github.com/rust-lang/cargo/pull/3409)
* [Fix `--message-format JSON` when rustc emits non-JSON warnings](https://github.com/rust-lang/cargo/pull/3410)

## Tooling

* [Test runners (binaries built with `--test`) now support a `--list` argument
  that lists the tests it contains](https://github.com/rust-lang/rust/pull/38185)
* [Test runners now support a `--exact` argument that makes the test filter
  match exactly, instead of matching only a substring of the test name](https://github.com/rust-lang/rust/pull/38181)
* [rustdoc supports a `--playground-url` flag](https://github.com/rust-lang/rust/pull/37763)
* [rustdoc provides more details about `#[should_panic]` errors](https://github.com/rust-lang/rust/pull/37749)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
