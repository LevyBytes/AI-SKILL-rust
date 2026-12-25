# s390x not-less-than predicates: `vec_all_nlt`, `vec_any_nlt`, `vec_all_nle` and `vec_any_nle`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_all_nlt`

```rust
/// All Elements Not Less Than
#[target_feature(enable = "vector")]
pub unsafe fn vec_all_nlt<T: VectorCompare>(a: T, b: T) -> i32;
```

## `vec_any_nlt`

```rust
/// Any Elements Not Less Than
#[target_feature(enable = "vector")]
pub unsafe fn vec_any_nlt<T: VectorCompare>(a: T, b: T) -> i32;
```

## `vec_all_nle`

```rust
/// All Elements Not Less Than or Equal
#[target_feature(enable = "vector")]
pub unsafe fn vec_all_nle<T: VectorCompare>(a: T, b: T) -> i32;
```

## `vec_any_nle`

```rust
/// Any Elements Not Less Than or Equal
#[target_feature(enable = "vector")]
pub unsafe fn vec_any_nle<T: VectorCompare>(a: T, b: T) -> i32;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5844).
