# Rust 1.20.0 (2017-08-31): Compatibility Notes

- [Functions with `'static` in their return types will now not be as usable as
  if they were using lifetime parameters instead.](https://github.com/rust-lang/rust/pull/42417)
- [The reimplementation of `{f32, f64}::is_sign_{negative, positive}` now
  takes the sign of NaN into account where previously didn't.](https://github.com/rust-lang/rust/pull/42430)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
