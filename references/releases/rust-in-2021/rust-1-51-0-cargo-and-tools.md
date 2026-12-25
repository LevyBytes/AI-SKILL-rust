# Rust 1.51.0 (2021-03-25): Cargo, Rustdoc and Misc

## Cargo

- [Added the `split-debuginfo` profile option to control the -Csplit-debuginfo
  codegen option.](https://github.com/rust-lang/cargo/pull/9112)
- [Added the `resolver` field to `Cargo.toml` to enable the new feature resolver
  and CLI option behavior.](https://github.com/rust-lang/cargo/pull/8997) Version 2 of the feature resolver will try
  to avoid unifying features of dependencies where that unification could be unwanted.
  Such as using the same dependency with a `std` feature in a build scripts and
  proc-macros, while using the `no-std` feature in the final binary. See the
  [Cargo book documentation](../../cargo/cargo-reference/features/resolver-version-two.md#feature-resolver-version-2) for more information on the feature.

## Rustdoc

- [Rustdoc will now include documentation for methods available from _nested_ `Deref` traits.](https://github.com/rust-lang/rust/pull/80653)
- [You can now provide a `--default-theme` flag which sets the default theme to use for
  documentation.](https://github.com/rust-lang/rust/pull/79642)

Various improvements to intra-doc links:

- [You can link to non-path primitives such as `slice`.](https://github.com/rust-lang/rust/pull/80181)
- [You can link to associated items.](https://github.com/rust-lang/rust/pull/74489)
- [You can now include generic parameters when linking to items, like `Vec<T>`.](https://github.com/rust-lang/rust/pull/76934)

## Misc

- [You can now pass `--include-ignored` to tests (e.g. with
  `cargo test -- --include-ignored`) to include testing tests marked `#[ignore]`.](https://github.com/rust-lang/rust/pull/80053)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
