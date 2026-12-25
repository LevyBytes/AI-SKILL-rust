# Rust 1.6.0 (2016-01-21): Cargo

* Cargo will look in `$CARGO_HOME/bin` for subcommands [by default](https://github.com/rust-lang/cargo/pull/2192).
* Cargo build scripts can specify their dependencies by emitting the
  [`rerun-if-changed`](https://github.com/rust-lang/cargo/pull/2134) key.
* crates.io will reject publication of crates with dependencies that
  have a wildcard version constraint. Crates with wildcard
  dependencies were seen to cause a variety of problems, as described
  in [RFC 1241](https://github.com/rust-lang/rfcs/blob/master/text/1241-no-wildcard-deps.md). Since 1.5 publication of such crates has emitted a
  warning.
* `cargo clean` [accepts a `--release` flag](https://github.com/rust-lang/cargo/pull/2131) to clean the
  release folder.  A variety of artifacts that Cargo failed to clean
  are now correctly deleted.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
