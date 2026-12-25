# AArch64 NEON `vdup_n`, `vdupq_n`, `vmov_n` and `vmovq_n` for `f64` and `p64`: broadcast of a scalar

AArch64 NEON lane and copy intrinsics, `std::arch::aarch64`. Stable since 1.59.0.

## `vdup`

```rust
/// Duplicate vector element to vector or scalar
#[target_feature(enable = "neon")]
pub fn vdup_n_p64(value: u64) -> poly64x1_t;

/// Duplicate vector element to vector or scalar
#[target_feature(enable = "neon")]
pub fn vdup_n_f64(value: f64) -> float64x1_t;

/// Duplicate vector element to vector or scalar
#[target_feature(enable = "neon")]
pub fn vdupq_n_p64(value: u64) -> poly64x2_t;

/// Duplicate vector element to vector or scalar
#[target_feature(enable = "neon")]
pub fn vdupq_n_f64(value: f64) -> float64x2_t;
```

## `vmov`

```rust
/// Duplicate vector element to vector or scalar
#[target_feature(enable = "neon")]
pub fn vmov_n_p64(value: u64) -> poly64x1_t;

/// Duplicate vector element to vector or scalar
#[target_feature(enable = "neon")]
pub fn vmov_n_f64(value: f64) -> float64x1_t;

/// Duplicate vector element to vector or scalar
#[target_feature(enable = "neon")]
pub fn vmovq_n_p64(value: u64) -> poly64x2_t;

/// Duplicate vector element to vector or scalar
#[target_feature(enable = "neon")]
pub fn vmovq_n_f64(value: f64) -> float64x2_t;
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/mod.rs#L267).
