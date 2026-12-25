# Rust 1.28.0 (2018-08-02): Cargo

- [Cargo will now no longer allow you to publish crates with build scripts that
  modify the `src` directory.](https://github.com/rust-lang/cargo/pull/5584/) The `src` directory in a crate should be
  considered to be immutable.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
