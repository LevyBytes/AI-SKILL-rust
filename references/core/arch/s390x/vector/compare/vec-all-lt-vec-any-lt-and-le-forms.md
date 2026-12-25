# s390x less-than predicates: `vec_all_lt`, `vec_any_lt`, `vec_all_le` and `vec_any_le`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_all_lt`

```rust
/// All Elements Less Than
#[target_feature(enable = "vector")]
pub unsafe fn vec_all_lt<T: VectorCompare>(a: T, b: T) -> i32;
```

## `vec_any_lt`

```rust
/// Any Elements Less Than
#[target_feature(enable = "vector")]
pub unsafe fn vec_any_lt<T: VectorCompare>(a: T, b: T) -> i32;
```

## `vec_all_le`

```rust
/// All Elements Less Than or Equal
#[target_feature(enable = "vector")]
pub unsafe fn vec_all_le<T: VectorCompare>(a: T, b: T) -> i32;
```

## `vec_any_le`

```rust
/// Any Elements Less Than or Equal
#[target_feature(enable = "vector")]
pub unsafe fn vec_any_le<T: VectorCompare>(a: T, b: T) -> i32;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5812).
