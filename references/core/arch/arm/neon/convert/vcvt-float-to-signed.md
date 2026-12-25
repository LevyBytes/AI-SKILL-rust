# NEON `vcvt_s16_f16`, `vcvt_s32_f32`, `vcvt_n_s16_f16` and `vcvt_n_s32_f32`: floats to signed integers

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcvt`

```rust
/// Floating-point convert to signed fixed-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_n_s16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvt_n_s16_f16(a: float16x4_t, const N: i32) -> int16x4_t;

/// Floating-point convert to signed fixed-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_n_s16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvtq_n_s16_f16(a: float16x8_t, const N: i32) -> int16x8_t;

/// Floating-point convert to fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_n_s32_f32)
#[target_feature(enable = "neon")]
pub fn vcvt_n_s32_f32(a: float32x2_t, const N: i32) -> int32x2_t;

/// Floating-point convert to fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_n_s32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtq_n_s32_f32(a: float32x4_t, const N: i32) -> int32x4_t;

/// Floating-point convert to signed fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_s16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvt_s16_f16(a: float16x4_t) -> int16x4_t;

/// Floating-point convert to signed fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_s16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvtq_s16_f16(a: float16x8_t) -> int16x8_t;

/// Floating-point convert to signed fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_s32_f32)
#[target_feature(enable = "neon")]
pub fn vcvt_s32_f32(a: float32x2_t) -> int32x2_t;
```

```rust
/// Floating-point convert to signed fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_s32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtq_s32_f32(a: float32x4_t) -> int32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L9111).
