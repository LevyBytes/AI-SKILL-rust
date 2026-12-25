# s390x copy up to the first zero: `vec_cp_until_zero` and `vec_cp_until_zero_cc`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_cp_until_zero`

```rust
/// Vector Copy Until Zero
#[target_feature(enable = "vector")]
pub unsafe fn vec_cp_until_zero<T: VectorCopyUntilZero>(a: T) -> T;
```

## `vec_cp_until_zero_cc`

```rust
/// Vector Copy Until Zero
#[target_feature(enable = "vector")]
pub unsafe fn vec_cp_until_zero_cc<T: VectorCopyUntilZeroCC>(a: T) -> (T, i32);
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5464).
