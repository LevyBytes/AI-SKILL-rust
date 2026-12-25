# AArch64 NEON `vmaxnmv` and `vmaxnmvq`: maximum number across a float vector

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmaxnmv`

```rust
/// Floating-point maximum number across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxnmv_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vmaxnmv_f16(a: float16x4_t) -> f16;

/// Floating-point maximum number across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxnmvq_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vmaxnmvq_f16(a: float16x8_t) -> f16;

/// Floating-point maximum number across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxnmv_f32)
#[target_feature(enable = "neon")]
pub fn vmaxnmv_f32(a: float32x2_t) -> f32;

/// Floating-point maximum number across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxnmvq_f64)
#[target_feature(enable = "neon")]
pub fn vmaxnmvq_f64(a: float64x2_t) -> f64;

/// Floating-point maximum number across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxnmvq_f32)
#[target_feature(enable = "neon")]
pub fn vmaxnmvq_f32(a: float32x4_t) -> f32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L12151).
