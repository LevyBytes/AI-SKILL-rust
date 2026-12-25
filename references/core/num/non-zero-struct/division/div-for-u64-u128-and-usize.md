# `/` with a `NonZero` divisor: `Div` for `u64`, `u128` and `usize`

## `Div<NonZero<u64>>` for `u64`

```rust
impl Div<NonZero<u64>> for u64 {
    fn div(self, other: NonZero<u64>) -> u64;
}
```

Stable since 1.51.0; const is nightly-only: `const_ops`.

Same as `self / other.get()`, but because `other` is a `NonZero<_>`,
there's never a runtime check for division-by-zero.

This operation rounds towards zero, truncating any fractional
part of the exact result, and cannot panic.

## `Div<NonZero<u128>>` for `u128`

```rust
impl Div<NonZero<u128>> for u128 {
    fn div(self, other: NonZero<u128>) -> u128;
}
```

Stable since 1.51.0; const is nightly-only: `const_ops`.

Same as `self / other.get()`, but because `other` is a `NonZero<_>`,
there's never a runtime check for division-by-zero.

This operation rounds towards zero, truncating any fractional
part of the exact result, and cannot panic.

## `Div<NonZero<usize>>` for `usize`

```rust
impl Div<NonZero<usize>> for usize {
    fn div(self, other: NonZero<usize>) -> usize;
}
```

Stable since 1.51.0; const is nightly-only: `const_ops`.

Same as `self / other.get()`, but because `other` is a `NonZero<_>`,
there's never a runtime check for division-by-zero.

This operation rounds towards zero, truncating any fractional
part of the exact result, and cannot panic.

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2495).
