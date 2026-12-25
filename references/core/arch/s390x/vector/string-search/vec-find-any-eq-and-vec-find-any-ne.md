# s390x membership masks: `vec_find_any_eq`, `vec_find_any_ne` and their `_cc` forms

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_find_any_eq`

```rust
/// Vector Find Any Element Equal with Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_find_any_eq<T: VectorFindAnyEq<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_find_any_ne`

```rust
/// Vector Find Any Element Not Equal with Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_find_any_ne<T: VectorFindAnyNe<U>, U>(a: T, b: U) -> T::Result;
```

## `vec_find_any_eq_cc`

```rust
/// Vector Find Any Element Equal with Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_find_any_eq_cc<T: VectorFindAnyEqCC<U>, U>(
    a: T,
    b: U,
) -> (T::Result, i32);
```

## `vec_find_any_ne_cc`

```rust
/// Vector Find Any Element Not Equal with Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_find_any_ne_cc<T: VectorFindAnyNeCC<U>, U>(
    a: T,
    b: U,
) -> (T::Result, i32);
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5008).
