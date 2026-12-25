# `%` with a `NonZero` divisor: `Rem` for `u8`, `u16`, `u32`, `u64`, `u128` and `usize`

## `Rem<NonZero<u8>>` for `u8`

```rust
impl Rem<NonZero<u8>> for u8 {
    fn rem(self, other: NonZero<u8>) -> u8;
}
```

Stable since 1.51.0; const is nightly-only: `const_ops`.

This operation satisfies `n % d == n - (n / d) * d`, and cannot panic.

## `Rem<NonZero<u16>>` for `u16`

```rust
impl Rem<NonZero<u16>> for u16 {
    fn rem(self, other: NonZero<u16>) -> u16;
}
```

Stable since 1.51.0; const is nightly-only: `const_ops`.

This operation satisfies `n % d == n - (n / d) * d`, and cannot panic.

## `Rem<NonZero<u32>>` for `u32`

```rust
impl Rem<NonZero<u32>> for u32 {
    fn rem(self, other: NonZero<u32>) -> u32;
}
```

Stable since 1.51.0; const is nightly-only: `const_ops`.

This operation satisfies `n % d == n - (n / d) * d`, and cannot panic.

## `Rem<NonZero<u64>>` for `u64`

```rust
impl Rem<NonZero<u64>> for u64 {
    fn rem(self, other: NonZero<u64>) -> u64;
}
```

Stable since 1.51.0; const is nightly-only: `const_ops`.

This operation satisfies `n % d == n - (n / d) * d`, and cannot panic.

## `Rem<NonZero<u128>>` for `u128`

```rust
impl Rem<NonZero<u128>> for u128 {
    fn rem(self, other: NonZero<u128>) -> u128;
}
```

Stable since 1.51.0; const is nightly-only: `const_ops`.

This operation satisfies `n % d == n - (n / d) * d`, and cannot panic.

## `Rem<NonZero<usize>>` for `usize`

```rust
impl Rem<NonZero<usize>> for usize {
    fn rem(self, other: NonZero<usize>) -> usize;
}
```

Stable since 1.51.0; const is nightly-only: `const_ops`.

This operation satisfies `n % d == n - (n / d) * d`, and cannot panic.

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2459).
