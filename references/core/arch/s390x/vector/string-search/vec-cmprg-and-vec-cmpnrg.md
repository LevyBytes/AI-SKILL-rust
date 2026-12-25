# s390x range masks: `vec_cmprg`, `vec_cmpnrg` and their `_cc` forms

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_cmprg`

```rust
/// Vector Compare Ranges
#[target_feature(enable = "vector")]
pub unsafe fn vec_cmprg<T: VectorCompareRange>(a: T, b: T, c: T) -> T::Result;
```

## `vec_cmpnrg`

```rust
/// Vector Compare Not in Ranges
#[target_feature(enable = "vector")]
pub unsafe fn vec_cmpnrg<T: VectorCompareRange>(a: T, b: T, c: T) -> T::Result;
```

## `vec_cmprg_cc`

```rust
/// Vector Compare Ranges with Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_cmprg_cc<T: VectorCompareRange>(
    a: T,
    b: T,
    c: T,
    d: *mut i32,
) -> T::Result;
```

## `vec_cmpnrg_cc`

```rust
/// Vector Compare Not in Ranges with Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_cmpnrg_cc<T: VectorCompareRange>(
    a: T,
    b: T,
    c: T,
    d: *mut i32,
) -> T::Result;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5537).
