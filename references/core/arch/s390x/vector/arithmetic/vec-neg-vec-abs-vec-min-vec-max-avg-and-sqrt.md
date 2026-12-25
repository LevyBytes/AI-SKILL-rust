# s390x operations on single lanes: `vec_neg`, `vec_abs`, `vec_nabs`, `vec_min`, `vec_max`, `vec_avg` and `vec_sqrt`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_neg`

```rust
/// Vector Negate
#[target_feature(enable = "vector")]
pub unsafe fn vec_neg<T: VectorNeg>(a: T) -> T;
```

## `vec_abs`

```rust
/// Vector Absolute
#[target_feature(enable = "vector")]
pub unsafe fn vec_abs<T: VectorAbs>(a: T) -> T;
```

## `vec_nabs`

```rust
/// Vector Negative Absolute
#[target_feature(enable = "vector")]
pub unsafe fn vec_nabs<T: VectorNabs>(a: T) -> T;
```

## `vec_min`

```rust
/// Vector  Minimum
#[target_feature(enable = "vector")]
pub unsafe fn vec_min<T: VectorMin<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_max`

```rust
/// Vector Maximum
#[target_feature(enable = "vector")]
pub unsafe fn vec_max<T: VectorMax<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_avg`

```rust
/// Vector Average
#[target_feature(enable = "vector")]
pub unsafe fn vec_avg<T: VectorAvg<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_sqrt`

```rust
/// Vector Square Root
#[target_feature(enable = "vector")]
pub unsafe fn vec_sqrt<T: VectorSqrt>(a: T) -> T;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L4148).
