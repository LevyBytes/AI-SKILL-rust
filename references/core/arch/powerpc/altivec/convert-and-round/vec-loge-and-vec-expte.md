# AltiVec logarithm and exponential estimates: `vec_loge` and `vec_expte`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_loge`

```rust
/// Vector Base-2 Logarithm Estimate
#[target_feature(enable = "altivec")]
pub unsafe fn vec_loge(a: vector_float) -> vector_float;
```

## `vec_expte`

```rust
/// Vector expte.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_expte(a: vector_float) -> vector_float;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L3728).
