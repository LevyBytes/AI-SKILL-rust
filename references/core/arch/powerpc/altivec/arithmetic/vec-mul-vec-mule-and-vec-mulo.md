# AltiVec multiplication: `vec_mul`, `vec_mule` and `vec_mulo`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_mul`

```rust
/// Vector Multiply
///
/// ## Purpose
/// Compute the products of corresponding elements of two vectors.
///
/// ## Result value
/// Each element of r receives the product of the corresponding elements of a and b.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_mul<T>(a: T, b: T) -> T
where
    T: VectorMul,;
```

## `vec_mule`

```rust
/// Vector Multiply Even
#[target_feature(enable = "altivec")]
pub unsafe fn vec_mule<T, U>(a: T, b: T) -> U
where
    T: VectorMulo<U>,;
```

## `vec_mulo`

```rust
/// Vector Multiply Odd
#[target_feature(enable = "altivec")]
pub unsafe fn vec_mulo<T, U>(a: T, b: T) -> U
where
    T: VectorMule<U>,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L4251).
