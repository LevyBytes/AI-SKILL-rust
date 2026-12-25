# Cargo 1.39 (2019-11-07): Nightly only

- Basic support for building the standard library directly from Cargo has been
  added.
  ([docs](../../cargo-reference/unstable-features/compiler-and-profile-settings/build-std.md#build-std))
  [#7216](https://github.com/rust-lang/cargo/pull/7216)
- Added `-Ztimings` feature to generate an HTML report on the time spent on
  individual compilation steps. This also may output completion steps on the
  console and JSON data.
  ([docs](../../cargo-reference/unstable-features/stabilized-and-removed/build-output-and-directories.md#timings))
  [#7311](https://github.com/rust-lang/cargo/pull/7311)
- Added ability to cross-compile doctests.
  ([docs](../../cargo-reference/unstable-features/stabilized-and-removed/targets-linking-and-doctests.md#doctest-xcompile))
  [#6892](https://github.com/rust-lang/cargo/pull/6892)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
