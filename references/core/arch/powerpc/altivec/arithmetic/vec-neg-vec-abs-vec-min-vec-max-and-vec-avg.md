# AltiVec sign, extremes and average: `vec_neg`, `vec_abs`, `vec_abss`, `vec_min`, `vec_max` and `vec_avg`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_neg`

```rust
/// Vector Negate
#[target_feature(enable = "altivec")]
pub unsafe fn vec_neg<T: VectorNeg>(a: T) -> T;
```

## `vec_abs`

```rust
/// Vector abs.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_abs<T>(a: T) -> T
where
    T: VectorAbs,;
```

## `vec_abss`

```rust
/// Vector abss.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_abss<T>(a: T) -> T
where
    T: VectorAbss,;
```

## `vec_min`

```rust
/// Vector min.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_min<T, U>(a: T, b: U) -> <T as VectorMin<U>>::Result
where
    T: VectorMin<U>,;
```

## `vec_max`

```rust
/// Vector max.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_max<T, U>(a: T, b: U) -> <T as VectorMax<U>>::Result
where
    T: VectorMax<U>,;
```

## `vec_avg`

```rust
/// Vector avg.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_avg<T, U>(a: T, b: U) -> <T as VectorAvg<U>>::Result
where
    T: VectorAvg<U>,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L4114).
