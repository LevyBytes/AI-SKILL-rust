# s390x NaN predicates: `vec_all_nan`, `vec_any_nan`, `vec_all_numeric` and `vec_any_numeric`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_all_nan`

```rust
/// All Elements Not a Number
#[target_feature(enable = "vector")]
pub unsafe fn vec_all_nan<T: VectorFpTestDataClass>(a: T) -> i32;
```

## `vec_any_nan`

```rust
/// Any Elements Not a Number
#[target_feature(enable = "vector")]
pub unsafe fn vec_any_nan<T: VectorFpTestDataClass>(a: T) -> i32;
```

## `vec_all_numeric`

```rust
/// All Elements Numeric
#[target_feature(enable = "vector")]
pub unsafe fn vec_all_numeric<T: VectorFpTestDataClass>(a: T) -> i32;
```

## `vec_any_numeric`

```rust
/// Any Elements Numeric
#[target_feature(enable = "vector")]
pub unsafe fn vec_any_numeric<T: VectorFpTestDataClass>(a: T) -> i32;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5334).
