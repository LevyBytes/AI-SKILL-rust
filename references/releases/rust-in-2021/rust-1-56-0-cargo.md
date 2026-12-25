# Rust 1.56.0 (2021-10-21): Cargo

- [Cargo supports specifying a minimum supported Rust version in Cargo.toml.](../../cargo/cargo-reference/the-manifest-format/rust-version/field-and-its-uses.md#the-rust-version-field)
  This has no effect at present on dependency version selection.
  We encourage crates to specify their minimum supported Rust version, and we encourage CI systems
  that support Rust code to include a crate's specified minimum version in the test matrix for that
  crate by default.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
