# AArch64 NEON `vminnm_f64`, `vminnmq_f64` and `vminnmh_f16`: minimum number

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vminnm`

```rust
/// Floating-point Minimum Number (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminnm_f64)
#[target_feature(enable = "neon")]
pub fn vminnm_f64(a: float64x1_t, b: float64x1_t) -> float64x1_t;

/// Floating-point Minimum Number (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminnmq_f64)
#[target_feature(enable = "neon")]
pub fn vminnmq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;
```

## `vminnmh`

```rust
/// Floating-point Minimum Number
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminnmh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vminnmh_f16(a: f16, b: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L12471).
