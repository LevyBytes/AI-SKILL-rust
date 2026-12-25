# Rust 1.27.0 (2018-06-21): Cargo and Misc

## Cargo

- [`cargo-metadata` now includes `authors`, `categories`, `keywords`,
  `readme`, and `repository` fields.](https://github.com/rust-lang/cargo/pull/5386/)
- [`cargo-metadata` now includes a package's `metadata` table.](https://github.com/rust-lang/cargo/pull/5360/)
- [Added the `--target-dir` optional argument.](https://github.com/rust-lang/cargo/pull/5393/) This allows you to specify
  a different directory than `target` for placing compilation artifacts.
- [Cargo will be adding automatic target inference for binaries, benchmarks,
  examples, and tests in the Rust 2018 edition.](https://github.com/rust-lang/cargo/pull/5335/) If your project specifies
  specific targets, e.g. using `[[bin]]`, and have other binaries in locations
  where cargo would infer a binary, Cargo will produce a warning. You can
  disable this feature ahead of time by setting any of the following to false:
  `autobins`, `autobenches`, `autoexamples`, `autotests`.
- [Cargo will now cache compiler information.](https://github.com/rust-lang/cargo/pull/5359/) This can be disabled by
  setting `CARGO_CACHE_RUSTC_INFO=0` in your environment.

## Misc

- [Added “The Rustc book” into the official documentation.](https://github.com/rust-lang/rust/pull/49707/)
  [“The Rustc book”](../../compiler/what-is-rustc.md) documents and teaches how to use the rustc compiler.
- [All books available on `doc.rust-lang.org` are now searchable.](https://github.com/rust-lang/rust/pull/49623/)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
