# s390x greater-than predicates: `vec_all_gt`, `vec_any_gt`, `vec_all_ge` and `vec_any_ge`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_all_gt`

```rust
/// All Elements Greater Than
#[target_feature(enable = "vector")]
pub unsafe fn vec_all_gt<T: VectorCompare>(a: T, b: T) -> i32;
```

## `vec_any_gt`

```rust
/// Any Elements Greater Than
#[target_feature(enable = "vector")]
pub unsafe fn vec_any_gt<T: VectorCompare>(a: T, b: T) -> i32;
```

## `vec_all_ge`

```rust
/// All Elements Greater Than or Equal
#[target_feature(enable = "vector")]
pub unsafe fn vec_all_ge<T: VectorCompare>(a: T, b: T) -> i32;
```

## `vec_any_ge`

```rust
/// Any Elements Greater Than or Equal
#[target_feature(enable = "vector")]
pub unsafe fn vec_any_ge<T: VectorCompare>(a: T, b: T) -> i32;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5828).
