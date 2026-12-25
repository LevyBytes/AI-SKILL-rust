# `SimdInt`: `reduce_and`, `reduce_or` and `reduce_xor`

## `reduce_and`

```rust
fn reduce_and(self) -> Self::Scalar
```

Required. Nightly-only: `portable_simd`.

Returns the cumulative bitwise "and" across the elements of the vector.

## `reduce_or`

```rust
fn reduce_or(self) -> Self::Scalar
```

Required. Nightly-only: `portable_simd`.

Returns the cumulative bitwise "or" across the elements of the vector.

## `reduce_xor`

```rust
fn reduce_xor(self) -> Self::Scalar
```

Required. Nightly-only: `portable_simd`.

Returns the cumulative bitwise "xor" across the elements of the vector.

Source: [`int.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/int.rs#L206).
