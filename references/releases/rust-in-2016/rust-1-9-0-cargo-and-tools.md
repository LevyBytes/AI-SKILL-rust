# Rust 1.9.0 (2016-05-26): Cargo and Misc

## Cargo

* [Cargo can now run concurrently](https://github.com/rust-lang/cargo/pull/2486).
* [Top-level overrides allow specific revisions of crates to be
  overridden through the entire crate graph](https://github.com/rust-lang/cargo/pull/2385).  This is intended
  to make upgrades easier for large projects, by allowing crates to be
  forked temporarily until they've been upgraded and republished.
* [Cargo exports a `CARGO_PKG_AUTHORS` environment variable](https://github.com/rust-lang/cargo/pull/2465).
* [Cargo will pass the contents of the `RUSTFLAGS` variable to `rustc`
  on the commandline](https://github.com/rust-lang/cargo/pull/2241). `rustc` arguments can also be specified
  in the `build.rustflags` configuration key.

## Misc

* [Passing the `--quiet` flag to a test runner will produce
  much-abbreviated output](https://github.com/rust-lang/rust/pull/31887).
* The Rust Project now publishes std binaries for the
  `mips-unknown-linux-musl`, `mipsel-unknown-linux-musl`, and
  `i586-pc-windows-msvc` targets.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
