# s390x sums of products: `vec_msum_u128`, `vec_gfmsum`, `vec_gfmsum_accum`, `vec_gfmsum_128` and `vec_gfmsum_accum_128`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_msum_u128`

```rust
/// Vector Multiply Sum Logical
#[target_feature(enable = "vector-enhancements-1")]
pub unsafe fn vec_msum_u128<const D: u32>(
    a: vector_unsigned_long_long,
    b: vector_unsigned_long_long,
    c: vector_unsigned_char,
) -> vector_unsigned_char;
```

## `vec_gfmsum`

```rust
/// Vector Galois Field Multiply Sum
#[target_feature(enable = "vector")]
pub unsafe fn vec_gfmsum<T: VectorGfmsum<U>, U>(a: T, b: T) -> U;
```

## `vec_gfmsum_accum`

```rust
/// Vector Galois Field Multiply Sum
#[target_feature(enable = "vector")]
pub unsafe fn vec_gfmsum_accum<T: VectorGfmsumAccum>(
    a: T,
    b: T,
    c: T::Result,
) -> T::Result;
```

## `vec_gfmsum_128`

```rust
/// Vector Galois Field Multiply Sum 128-bits
#[target_feature(enable = "vector")]
pub unsafe fn vec_gfmsum_128(
    a: vector_unsigned_long_long,
    b: vector_unsigned_long_long,
) -> vector_unsigned_char;
```

## `vec_gfmsum_accum_128`

```rust
/// Vector Galois Field Multiply Sum and Accumulate 128-bits
#[target_feature(enable = "vector")]
pub unsafe fn vec_gfmsum_accum_128(
    a: vector_unsigned_long_long,
    b: vector_unsigned_long_long,
    c: vector_unsigned_char,
) -> vector_unsigned_char;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5484).
