# NEON `vmin` and `vminq` for floats and signed integers: minimum

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmin`

```rust
/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmin_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vmin_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vminq_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmin_f32)
#[target_feature(enable = "neon")]
pub fn vmin_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminq_f32)
#[target_feature(enable = "neon")]
pub fn vminq_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;

/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmin_s8)
#[target_feature(enable = "neon")]
pub fn vmin_s8(a: int8x8_t, b: int8x8_t) -> int8x8_t;

/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminq_s8)
#[target_feature(enable = "neon")]
pub fn vminq_s8(a: int8x16_t, b: int8x16_t) -> int8x16_t;

/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmin_s16)
#[target_feature(enable = "neon")]
pub fn vmin_s16(a: int16x4_t, b: int16x4_t) -> int16x4_t;
```

```rust
/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminq_s16)
#[target_feature(enable = "neon")]
pub fn vminq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;

/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmin_s32)
#[target_feature(enable = "neon")]
pub fn vmin_s32(a: int32x2_t, b: int32x2_t) -> int32x2_t;

/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminq_s32)
#[target_feature(enable = "neon")]
pub fn vminq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L28221).
