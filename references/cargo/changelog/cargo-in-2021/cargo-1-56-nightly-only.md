# Cargo 1.56 (2021-10-21): Nightly only

- Added `[future-incompat-report]` config section.
  [#9774](https://github.com/rust-lang/cargo/pull/9774)
- Fixed value-after-table error with custom named profiles.
  [#9789](https://github.com/rust-lang/cargo/pull/9789)
- Added the `different-binary-name` feature to support specifying a
  non-rust-identifier for a binary name.
  [docs](../../cargo-reference/unstable-features/output-and-reports/artifact-paths-and-names.md#different-binary-name)
  [#9627](https://github.com/rust-lang/cargo/pull/9627)
- Added a profile option to select the codegen backend.
  [docs](../../cargo-reference/unstable-features/compiler-and-profile-settings/codegen-backend.md)
  [#9118](https://github.com/rust-lang/cargo/pull/9118)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
