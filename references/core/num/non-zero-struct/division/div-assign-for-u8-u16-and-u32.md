# `/=` with a `NonZero` divisor: `DivAssign` for `u8`, `u16` and `u32`

## `DivAssign<NonZero<u8>>` for `u8`

```rust
impl DivAssign<NonZero<u8>> for u8 {
    fn div_assign(&mut self, other: NonZero<u8>);
}
```

Stable since 1.79.0; const is nightly-only: `const_ops`.

Same as `self /= other.get()`, but because `other` is a `NonZero<_>`,
there's never a runtime check for division-by-zero.

This operation rounds towards zero, truncating any fractional
part of the exact result, and cannot panic.

## `DivAssign<NonZero<u16>>` for `u16`

```rust
impl DivAssign<NonZero<u16>> for u16 {
    fn div_assign(&mut self, other: NonZero<u16>);
}
```

Stable since 1.79.0; const is nightly-only: `const_ops`.

Same as `self /= other.get()`, but because `other` is a `NonZero<_>`,
there's never a runtime check for division-by-zero.

This operation rounds towards zero, truncating any fractional
part of the exact result, and cannot panic.

## `DivAssign<NonZero<u32>>` for `u32`

```rust
impl DivAssign<NonZero<u32>> for u32 {
    fn div_assign(&mut self, other: NonZero<u32>);
}
```

Stable since 1.79.0; const is nightly-only: `const_ops`.

Same as `self /= other.get()`, but because `other` is a `NonZero<_>`,
there's never a runtime check for division-by-zero.

This operation rounds towards zero, truncating any fractional
part of the exact result, and cannot panic.

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2459).
