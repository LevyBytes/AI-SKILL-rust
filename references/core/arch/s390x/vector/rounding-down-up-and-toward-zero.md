# s390x rounding in a fixed direction: `vec_floor`, `vec_roundm`, `vec_ceil`, `vec_roundp`, `vec_trunc` and `vec_roundz`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_floor`

```rust
/// Vector Floor
#[target_feature(enable = "vector")]
pub unsafe fn vec_floor<T: VectorFloor>(a: T) -> T;
```

## `vec_roundm`

```rust
/// Vector Round toward Negative Infinity
///
/// Returns a vector containing the largest representable floating-point integral values less
/// than or equal to the values of the corresponding elements of the given vector.
#[target_feature(enable = "vector")]
pub unsafe fn vec_roundm<T: VectorFloor>(a: T) -> T;
```

## `vec_ceil`

```rust
/// Vector Ceil
#[target_feature(enable = "vector")]
pub unsafe fn vec_ceil<T: VectorCeil>(a: T) -> T;
```

## `vec_roundp`

```rust
/// Vector Round toward Positive Infinity
///
/// Returns a vector containing the smallest representable floating-point integral values greater
/// than or equal to the values of the corresponding elements of the given vector.
#[target_feature(enable = "vector")]
pub unsafe fn vec_roundp<T: VectorCeil>(a: T) -> T;
```

## `vec_trunc`

```rust
/// Vector Truncate
///
/// Returns a vector containing the truncated values of the corresponding elements of the given vector.
/// Each element of the result contains the value of the corresponding element of a, truncated to an integral value.
#[target_feature(enable = "vector")]
pub unsafe fn vec_trunc<T: VectorTrunc>(a: T) -> T;
```

## `vec_roundz`

```rust
/// Vector Round toward Zero
///
/// Returns a vector containing the truncated values of the corresponding elements of the given vector.
/// Each element of the result contains the value of the corresponding element of a, truncated to an integral value.
#[target_feature(enable = "vector")]
pub unsafe fn vec_roundz<T: VectorTrunc>(a: T) -> T;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L4354).
