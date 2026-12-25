# Rust 1.32.0 (2019-01-17): Compatibility Notes

- [The argument types for AVX's
  `_mm256_stream_si256`, `_mm256_stream_pd`, `_mm256_stream_ps`](https://github.com/rust-lang/rust/pull/55610/) have
  been changed from `*const` to `*mut` as the previous implementation
  was unsound.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
