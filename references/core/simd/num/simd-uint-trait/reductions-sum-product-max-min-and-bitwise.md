# `SimdUint`: reductions with `reduce_sum`, `reduce_product`, `reduce_max`, `reduce_min`, `reduce_and`, `reduce_or` and `reduce_xor`

## `reduce_sum`

```rust
fn reduce_sum(self) -> Self::Scalar
```

Required. Nightly-only: `portable_simd`.

Returns the sum of the elements of the vector, with wrapping addition.

## `reduce_product`

```rust
fn reduce_product(self) -> Self::Scalar
```

Required. Nightly-only: `portable_simd`.

Returns the product of the elements of the vector, with wrapping multiplication.

## `reduce_max`

```rust
fn reduce_max(self) -> Self::Scalar
```

Required. Nightly-only: `portable_simd`.

Returns the maximum element in the vector.

## `reduce_min`

```rust
fn reduce_min(self) -> Self::Scalar
```

Required. Nightly-only: `portable_simd`.

Returns the minimum element in the vector.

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

Source: [`uint.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/uint.rs#L77).
