# Rust 1.9.0 (2016-05-26): Compatibility Notes

* [`std::sync::Once` is poisoned if its initialization function
  fails](https://github.com/rust-lang/rust/pull/32325).
* [It is illegal to define methods with the same name in overlapping
  inherent `impl` blocks](https://github.com/rust-lang/rust/pull/31925).
* [`fn` item types are zero sized, and each `fn` names a unique
  type](https://github.com/rust-lang/rust/pull/31710). This will break code that transmutes `fn`s, so calling
  `transmute` on a `fn` type will generate a warning for a few cycles,
  then will be converted to an error.
* [Improvements to const evaluation may trigger new errors when integer
  literals are out of range](https://github.com/rust-lang/rust/pull/30587).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
