# AArch64 NEON `vcmla_rot270` and `vcmlaq_rot270`: complex multiply-accumulate, rotated by 270 degrees

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcmla_rot270`

```rust
/// Floating-point complex multiply accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcmla_rot270_f16)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma,neon,fp16")]
pub fn vcmla_rot270_f16(a: float16x4_t, b: float16x4_t, c: float16x4_t) -> float16x4_t;

/// Floating-point complex multiply accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcmlaq_rot270_f16)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma,neon,fp16")]
pub fn vcmlaq_rot270_f16(a: float16x8_t, b: float16x8_t, c: float16x8_t) -> float16x8_t;

/// Floating-point complex multiply accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcmla_rot270_f32)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma")]
pub fn vcmla_rot270_f32(a: float32x2_t, b: float32x2_t, c: float32x2_t) -> float32x2_t;

/// Floating-point complex multiply accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcmlaq_rot270_f32)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma")]
pub fn vcmlaq_rot270_f32(a: float32x4_t, b: float32x4_t, c: float32x4_t) -> float32x4_t;

/// Floating-point complex multiply accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcmlaq_rot270_f64)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma")]
pub fn vcmlaq_rot270_f64(a: float64x2_t, b: float64x2_t, c: float64x2_t) -> float64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L3872).
