# `/=` with a `NonZero` divisor: `DivAssign` for `u64`, `u128` and `usize`

## `DivAssign<NonZero<u64>>` for `u64`

```rust
impl DivAssign<NonZero<u64>> for u64 {
    fn div_assign(&mut self, other: NonZero<u64>);
}
```

Stable since 1.79.0; const is nightly-only: `const_ops`.

Same as `self /= other.get()`, but because `other` is a `NonZero<_>`,
there's never a runtime check for division-by-zero.

This operation rounds towards zero, truncating any fractional
part of the exact result, and cannot panic.

## `DivAssign<NonZero<u128>>` for `u128`

```rust
impl DivAssign<NonZero<u128>> for u128 {
    fn div_assign(&mut self, other: NonZero<u128>);
}
```

Stable since 1.79.0; const is nightly-only: `const_ops`.

Same as `self /= other.get()`, but because `other` is a `NonZero<_>`,
there's never a runtime check for division-by-zero.

This operation rounds towards zero, truncating any fractional
part of the exact result, and cannot panic.

## `DivAssign<NonZero<usize>>` for `usize`

```rust
impl DivAssign<NonZero<usize>> for usize {
    fn div_assign(&mut self, other: NonZero<usize>);
}
```

Stable since 1.79.0; const is nightly-only: `const_ops`.

Same as `self /= other.get()`, but because `other` is a `NonZero<_>`,
there's never a runtime check for division-by-zero.

This operation rounds towards zero, truncating any fractional
part of the exact result, and cannot panic.

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2495).
