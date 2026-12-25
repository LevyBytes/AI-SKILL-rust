# s390x not-greater-than predicates: `vec_all_ngt`, `vec_any_ngt`, `vec_all_nge` and `vec_any_nge`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_all_ngt`

```rust
/// All Elements Not Greater Than
#[target_feature(enable = "vector")]
pub unsafe fn vec_all_ngt<T: VectorCompare>(a: T, b: T) -> i32;
```

## `vec_any_ngt`

```rust
/// Any Elements Not Greater Than
#[target_feature(enable = "vector")]
pub unsafe fn vec_any_ngt<T: VectorCompare>(a: T, b: T) -> i32;
```

## `vec_all_nge`

```rust
/// All Elements Not Greater Than or Equal
#[target_feature(enable = "vector")]
pub unsafe fn vec_all_nge<T: VectorCompare>(a: T, b: T) -> i32;
```

## `vec_any_nge`

```rust
/// Any Elements Not Greater Than or Equal
#[target_feature(enable = "vector")]
pub unsafe fn vec_any_nge<T: VectorCompare>(a: T, b: T) -> i32;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5860).
