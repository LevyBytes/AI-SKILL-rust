# s390x index of a set member or zero: `vec_find_any_eq_or_0_idx`, `vec_find_any_ne_or_0_idx` and their `_cc` forms

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_find_any_eq_or_0_idx`

```rust
/// Vector Find Any Element Equal or Zero Index with Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_find_any_eq_or_0_idx<T: VectorFindAnyEqOrZeroIdx<U>, U>(
    a: T,
    b: U,
) -> T::Result;
```

## `vec_find_any_ne_or_0_idx`

```rust
/// Vector Find Any Element Not Equal or Zero Index with Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_find_any_ne_or_0_idx<T: VectorFindAnyNeOrZeroIdx<U>, U>(
    a: T,
    b: U,
) -> T::Result;
```

## `vec_find_any_eq_or_0_idx_cc`

```rust
/// Vector Find Any Element Equal or Zero Index with Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_find_any_eq_or_0_idx_cc<T: VectorFindAnyEqOrZeroIdxCC<U>, U>(
    a: T,
    b: U,
) -> (T::Result, i32);
```

## `vec_find_any_ne_or_0_idx_cc`

```rust
/// Vector Find Any Element Not Equal or Zero Index with Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_find_any_ne_or_0_idx_cc<T: VectorFindAnyNeOrZeroIdxCC<U>, U>(
    a: T,
    b: U,
) -> (T::Result, i32);
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5008).
