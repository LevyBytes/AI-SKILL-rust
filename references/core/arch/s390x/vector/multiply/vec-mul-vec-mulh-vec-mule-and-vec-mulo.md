# s390x multiplication: `vec_mul`, `vec_mulh`, `vec_mule` and `vec_mulo`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_mul`

```rust
/// Vector Multiply
///
/// ## Purpose
/// Compute the products of corresponding elements of two vectors.
///
/// ## Result value
/// Each element of r receives the product of the corresponding elements of a and b.
#[target_feature(enable = "vector")]
pub unsafe fn vec_mul<T: VectorMul>(a: T, b: T) -> T;
```

## `vec_mulh`

```rust
/// Vector Multiply High
#[target_feature(enable = "vector")]
pub unsafe fn vec_mulh<T: VectorMulh<U>, U>(a: T, b: T) -> U;
```

## `vec_mule`

```rust
/// Vector Multiply Even
#[target_feature(enable = "vector")]
pub unsafe fn vec_mule<T: VectorMule<U>, U>(a: T, b: T) -> U;
```

## `vec_mulo`

```rust
/// Vector Multiply Odd
#[target_feature(enable = "vector")]
pub unsafe fn vec_mulo<T: VectorMulo<U>, U>(a: T, b: T) -> U;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L4178).
