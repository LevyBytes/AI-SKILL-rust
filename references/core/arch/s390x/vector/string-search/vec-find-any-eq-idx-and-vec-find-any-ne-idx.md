# s390x index of a set member: `vec_find_any_eq_idx`, `vec_find_any_ne_idx` and their `_cc` forms

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_find_any_eq_idx`

```rust
/// Vector Find Any Element Equal Index with Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_find_any_eq_idx<T: VectorFindAnyEqIdx<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_find_any_ne_idx`

```rust
/// Vector Find Any Element Not Equal Index with Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_find_any_ne_idx<T: VectorFindAnyNeIdx<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_find_any_eq_idx_cc`

```rust
/// Vector Find Any Element Equal Index with Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_find_any_eq_idx_cc<T: VectorFindAnyEqIdxCC<U>, U>(
    a: T,
    b: U,
) -> (T::Result, i32);
```

## `vec_find_any_ne_idx_cc`

```rust
/// Vector Find Any Element Not Equal Index with Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_find_any_ne_idx_cc<T: VectorFindAnyNeIdxCC<U>, U>(
    a: T,
    b: U,
) -> (T::Result, i32);
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5008).
