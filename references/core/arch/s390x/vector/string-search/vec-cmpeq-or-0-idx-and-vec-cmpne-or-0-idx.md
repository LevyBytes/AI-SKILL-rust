# s390x index of an equal element, a different one or zero: `vec_cmpeq_or_0_idx`, `vec_cmpne_or_0_idx` and their `_cc` forms

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_cmpeq_or_0_idx`

```rust
/// Vector Compare Equal or Zero Index
#[target_feature(enable = "vector")]
pub unsafe fn vec_cmpeq_or_0_idx<T: VectorEqualityIdx>(a: T, b: T) -> T::Result;
```

## `vec_cmpne_or_0_idx`

```rust
/// Vector Compare Not Equal or Zero Index
#[target_feature(enable = "vector")]
pub unsafe fn vec_cmpne_or_0_idx<T: VectorEqualityIdx>(a: T, b: T) -> T::Result;
```

## `vec_cmpeq_or_0_idx_cc`

```rust
/// Vector Compare Equal or Zero Index with Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_cmpeq_or_0_idx_cc<T: VectorEqualityIdx>(a: T, b: T) -> (T::Result, i32);
```

## `vec_cmpne_or_0_idx_cc`

```rust
/// Vector Compare Not Equal or Zero Index with Condition Code
#[target_feature(enable = "vector")]
pub unsafe fn vec_cmpne_or_0_idx_cc<T: VectorEqualityIdx>(a: T, b: T) -> (T::Result, i32);
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5751).
