# AArch64 NEON `vsub_f64`, `vsubq_f64`, `vsubd` and `vsubh_f16`: subtract

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vsub`

```rust
/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsub_f64)
#[target_feature(enable = "neon")]
pub fn vsub_f64(a: float64x1_t, b: float64x1_t) -> float64x1_t;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsubq_f64)
#[target_feature(enable = "neon")]
pub fn vsubq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;
```

## `vsubd`

```rust
/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsubd_s64)
#[target_feature(enable = "neon")]
pub fn vsubd_s64(a: i64, b: i64) -> i64;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsubd_u64)
#[target_feature(enable = "neon")]
pub fn vsubd_u64(a: u64, b: u64) -> u64;
```

## `vsubh`

```rust
/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsubh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vsubh_f16(a: f16, b: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L25955).
