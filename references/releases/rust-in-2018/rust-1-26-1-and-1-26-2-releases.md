# Rust 1.26.1 (2018-05-29) and 1.26.2 (2018-06-05)

## Rust 1.26.1 (2018-05-29)

### Tools

- [RLS now works on Windows.](https://github.com/rust-lang/rust/issues/50646)
- [Rustfmt stopped badly formatting text in some cases.](https://github.com/rust-lang-nursery/rustfmt/issues/2695)

### Compatibility Notes

- [`fn main() -> impl Trait` no longer works for non-Termination
  trait.](https://github.com/rust-lang/rust/pull/50656)
  This reverts an accidental stabilization.
- [`NaN > NaN` no longer returns true in const-fn contexts.](https://github.com/rust-lang/rust/pull/50812)
- [Prohibit using turbofish for `impl Trait` in method arguments.](https://github.com/rust-lang/rust/issues/50950)

## Rust 1.26.2 (2018-06-05)

### Compatibility Notes

- [The borrow checker was fixed to avoid unsoundness when using match ergonomics.](https://github.com/rust-lang/rust/issues/51117)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
