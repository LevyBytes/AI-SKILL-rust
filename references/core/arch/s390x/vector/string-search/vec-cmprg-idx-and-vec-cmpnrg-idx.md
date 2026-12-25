# s390x index of an element in a range: `vec_cmprg_idx`, `vec_cmpnrg_idx` and their `_cc` forms

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_cmprg_idx`

```rust
/// Vector Compare Ranges Index
#[target_feature(enable = "vector")]
pub unsafe fn vec_cmprg_idx<T: VectorCompareRange>(a: T, b: T, c: T) -> T::Result;
```

## `vec_cmpnrg_idx`

```rust
/// Vector Compare Not in Ranges Index
#[target_feature(enable = "vector")]
pub unsafe fn vec_cmpnrg_idx<T: VectorCompareRange>(a: T, b: T, c: T) -> T::Result;
```

## `vec_cmprg_idx_cc`

```rust
/// Vector Compare Ranges Index with Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_cmprg_idx_cc<T: VectorCompareRange>(
    a: T,
    b: T,
    c: T,
    d: *mut i32,
) -> T::Result;
```

## `vec_cmpnrg_idx_cc`

```rust
/// Vector Compare Not in Ranges Index with Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_cmpnrg_idx_cc<T: VectorCompareRange>(
    a: T,
    b: T,
    c: T,
    d: *mut i32,
) -> T::Result;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5553).
