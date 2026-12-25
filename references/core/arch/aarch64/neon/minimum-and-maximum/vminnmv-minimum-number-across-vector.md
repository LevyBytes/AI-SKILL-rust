# AArch64 NEON `vminnmv` and `vminnmvq`: minimum number across a float vector

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vminnmv`

```rust
/// Floating-point minimum number across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminnmv_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vminnmv_f16(a: float16x4_t) -> f16;

/// Floating-point minimum number across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminnmvq_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vminnmvq_f16(a: float16x8_t) -> f16;

/// Floating-point minimum number across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminnmv_f32)
#[target_feature(enable = "neon")]
pub fn vminnmv_f32(a: float32x2_t) -> f32;

/// Floating-point minimum number across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminnmvq_f64)
#[target_feature(enable = "neon")]
pub fn vminnmvq_f64(a: float64x2_t) -> f64;

/// Floating-point minimum number across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminnmvq_f32)
#[target_feature(enable = "neon")]
pub fn vminnmvq_f32(a: float32x4_t) -> f32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L12521).
