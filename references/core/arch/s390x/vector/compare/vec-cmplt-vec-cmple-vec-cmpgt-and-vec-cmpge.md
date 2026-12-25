# s390x ordering masks: `vec_cmplt`, `vec_cmple`, `vec_cmpgt` and `vec_cmpge`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_cmplt`

```rust
/// Vector Compare Less
#[target_feature(enable = "vector")]
pub unsafe fn vec_cmplt<T: VectorComparePredicate>(a: T, b: T) -> T::Result;
```

## `vec_cmple`

```rust
/// Vector Compare Less Than or Equal
#[target_feature(enable = "vector")]
pub unsafe fn vec_cmple<T: VectorComparePredicate>(a: T, b: T) -> T::Result;
```

## `vec_cmpgt`

```rust
/// Vector Compare Greater Than
#[target_feature(enable = "vector")]
pub unsafe fn vec_cmpgt<T: VectorComparePredicate>(a: T, b: T) -> T::Result;
```

## `vec_cmpge`

```rust
/// Vector Compare Greater Than or Equal
#[target_feature(enable = "vector")]
pub unsafe fn vec_cmpge<T: VectorComparePredicate>(a: T, b: T) -> T::Result;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5707).
