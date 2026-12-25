# `%=` with a `NonZero` divisor: `RemAssign` for `u8`, `u16`, `u32`, `u64`, `u128` and `usize`

## `RemAssign<NonZero<u8>>` for `u8`

```rust
impl RemAssign<NonZero<u8>> for u8 {
    fn rem_assign(&mut self, other: NonZero<u8>);
}
```

Stable since 1.79.0; const is nightly-only: `const_ops`.

This operation satisfies `n % d == n - (n / d) * d`, and cannot panic.

## `RemAssign<NonZero<u16>>` for `u16`

```rust
impl RemAssign<NonZero<u16>> for u16 {
    fn rem_assign(&mut self, other: NonZero<u16>);
}
```

Stable since 1.79.0; const is nightly-only: `const_ops`.

This operation satisfies `n % d == n - (n / d) * d`, and cannot panic.

## `RemAssign<NonZero<u32>>` for `u32`

```rust
impl RemAssign<NonZero<u32>> for u32 {
    fn rem_assign(&mut self, other: NonZero<u32>);
}
```

Stable since 1.79.0; const is nightly-only: `const_ops`.

This operation satisfies `n % d == n - (n / d) * d`, and cannot panic.

## `RemAssign<NonZero<u64>>` for `u64`

```rust
impl RemAssign<NonZero<u64>> for u64 {
    fn rem_assign(&mut self, other: NonZero<u64>);
}
```

Stable since 1.79.0; const is nightly-only: `const_ops`.

This operation satisfies `n % d == n - (n / d) * d`, and cannot panic.

## `RemAssign<NonZero<u128>>` for `u128`

```rust
impl RemAssign<NonZero<u128>> for u128 {
    fn rem_assign(&mut self, other: NonZero<u128>);
}
```

Stable since 1.79.0; const is nightly-only: `const_ops`.

This operation satisfies `n % d == n - (n / d) * d`, and cannot panic.

## `RemAssign<NonZero<usize>>` for `usize`

```rust
impl RemAssign<NonZero<usize>> for usize {
    fn rem_assign(&mut self, other: NonZero<usize>);
}
```

Stable since 1.79.0; const is nightly-only: `const_ops`.

This operation satisfies `n % d == n - (n / d) * d`, and cannot panic.

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2459).
