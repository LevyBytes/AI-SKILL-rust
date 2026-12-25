# AArch64 NEON `vmaxv` and `vmaxvq` for floats and signed integers: maximum across a vector

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmaxv`

```rust
/// Floating-point maximum number across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxv_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vmaxv_f16(a: float16x4_t) -> f16;

/// Floating-point maximum number across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxvq_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vmaxvq_f16(a: float16x8_t) -> f16;

/// Horizontal vector max.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxv_f32)
#[target_feature(enable = "neon")]
pub fn vmaxv_f32(a: float32x2_t) -> f32;

/// Horizontal vector max.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxvq_f32)
#[target_feature(enable = "neon")]
pub fn vmaxvq_f32(a: float32x4_t) -> f32;

/// Horizontal vector max.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxvq_f64)
#[target_feature(enable = "neon")]
pub fn vmaxvq_f64(a: float64x2_t) -> f64;

/// Horizontal vector max.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxv_s8)
#[target_feature(enable = "neon")]
pub fn vmaxv_s8(a: int8x8_t) -> i8;

/// Horizontal vector max.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxvq_s8)
#[target_feature(enable = "neon")]
pub fn vmaxvq_s8(a: int8x16_t) -> i8;
```

```rust
/// Horizontal vector max.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxv_s16)
#[target_feature(enable = "neon")]
pub fn vmaxv_s16(a: int16x4_t) -> i16;

/// Horizontal vector max.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxvq_s16)
#[target_feature(enable = "neon")]
pub fn vmaxvq_s16(a: int16x8_t) -> i16;

/// Horizontal vector max.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxv_s32)
#[target_feature(enable = "neon")]
pub fn vmaxv_s32(a: int32x2_t) -> i32;

/// Horizontal vector max.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxvq_s32)
#[target_feature(enable = "neon")]
pub fn vmaxvq_s32(a: int32x4_t) -> i32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L12233).
