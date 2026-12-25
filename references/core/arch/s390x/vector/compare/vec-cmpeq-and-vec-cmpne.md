# s390x equality masks: `vec_cmpeq` and `vec_cmpne`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_cmpeq`

```rust
/// Vector Compare Equal
#[target_feature(enable = "vector")]
pub unsafe fn vec_cmpeq<T: VectorEquality>(a: T, b: T) -> T::Result;
```

## `vec_cmpne`

```rust
/// Vector Compare Not Equal
#[target_feature(enable = "vector")]
pub unsafe fn vec_cmpne<T: VectorEquality>(a: T, b: T) -> T::Result;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5675).
