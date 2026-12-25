# `/` with a `NonZero` divisor: `Div` for `u8`, `u16` and `u32`

## `Div<NonZero<u8>>` for `u8`

```rust
impl Div<NonZero<u8>> for u8 {
    fn div(self, other: NonZero<u8>) -> u8;
}
```

Stable since 1.51.0; const is nightly-only: `const_ops`.

Same as `self / other.get()`, but because `other` is a `NonZero<_>`,
there's never a runtime check for division-by-zero.

This operation rounds towards zero, truncating any fractional
part of the exact result, and cannot panic.

## `Div<NonZero<u16>>` for `u16`

```rust
impl Div<NonZero<u16>> for u16 {
    fn div(self, other: NonZero<u16>) -> u16;
}
```

Stable since 1.51.0; const is nightly-only: `const_ops`.

Same as `self / other.get()`, but because `other` is a `NonZero<_>`,
there's never a runtime check for division-by-zero.

This operation rounds towards zero, truncating any fractional
part of the exact result, and cannot panic.

## `Div<NonZero<u32>>` for `u32`

```rust
impl Div<NonZero<u32>> for u32 {
    fn div(self, other: NonZero<u32>) -> u32;
}
```

Stable since 1.51.0; const is nightly-only: `const_ops`.

Same as `self / other.get()`, but because `other` is a `NonZero<_>`,
there's never a runtime check for division-by-zero.

This operation rounds towards zero, truncating any fractional
part of the exact result, and cannot panic.

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2459).
