# NEON `vcvt_f16_f32`, `vcvt_f32_f16`, `vcvt_f16_s16`, `vcvt_f32_s32` and `vcvt_n_f32_s32`: float width, and signed integers to floats

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcvt`

```rust
/// Floating-point convert to lower precision narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_f16_f32)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vcvt_f16_f32(a: float32x4_t) -> float16x4_t;

/// Floating-point convert to higher precision long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_f32_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vcvt_f32_f16(a: float16x4_t) -> float32x4_t;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_f16_s16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvt_f16_s16(a: int16x4_t) -> float16x4_t;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_f16_s16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvtq_f16_s16(a: int16x8_t) -> float16x8_t;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_f32_s32)
#[target_feature(enable = "neon")]
pub fn vcvt_f32_s32(a: int32x2_t) -> float32x2_t;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_f32_s32)
#[target_feature(enable = "neon")]
pub fn vcvtq_f32_s32(a: int32x4_t) -> float32x4_t;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_n_f16_s16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvt_n_f16_s16(a: int16x4_t, const N: i32) -> float16x4_t;
```

```rust
/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_n_f16_s16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvtq_n_f16_s16(a: int16x8_t, const N: i32) -> float16x8_t;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_n_f32_s32)
#[target_feature(enable = "neon")]
pub fn vcvt_n_f32_s32(a: int32x2_t, const N: i32) -> float32x2_t;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_n_f32_s32)
#[target_feature(enable = "neon")]
pub fn vcvtq_n_f32_s32(a: int32x4_t, const N: i32) -> float32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L8601).
