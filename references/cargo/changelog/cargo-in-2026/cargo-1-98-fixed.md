# Cargo 1.98 (2026-08-20): fixes

[c25859fa...rust-1.98.0](https://github.com/rust-lang/cargo/compare/c25859fa...rust-1.98.0)

## Fixed

- Strip the trailing carriage return from tokens of `cargo:token-from-stdout`
  credential providers. This was a regression in 1.96 that caused a confusing
  "failed to parse header value" error on Windows.
  [#17081](https://github.com/rust-lang/cargo/pull/17081)
- Ensure error messages are lower case
  [#17037](https://github.com/rust-lang/cargo/pull/17037)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#cargo-198-2026-08-20).
