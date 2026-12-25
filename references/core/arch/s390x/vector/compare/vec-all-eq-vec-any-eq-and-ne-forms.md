# s390x equality predicates: `vec_all_eq`, `vec_any_eq`, `vec_all_ne` and `vec_any_ne`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_all_eq`

```rust
/// All Elements Equal
#[target_feature(enable = "vector")]
pub unsafe fn vec_all_eq<T: VectorEquality>(a: T, b: T) -> i32;
```

## `vec_any_eq`

```rust
/// Any Element Equal
#[target_feature(enable = "vector")]
pub unsafe fn vec_any_eq<T: VectorEquality>(a: T, b: T) -> i32;
```

## `vec_all_ne`

```rust
/// All Elements Not Equal
#[target_feature(enable = "vector")]
pub unsafe fn vec_all_ne<T: VectorEquality>(a: T, b: T) -> i32;
```

## `vec_any_ne`

```rust
/// Any Element Not Equal
#[target_feature(enable = "vector")]
pub unsafe fn vec_any_ne<T: VectorEquality>(a: T, b: T) -> i32;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5780).
