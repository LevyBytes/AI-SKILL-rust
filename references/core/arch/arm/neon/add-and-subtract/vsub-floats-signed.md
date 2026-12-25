# NEON `vsub` and `vsubq` for floats and signed integers: subtract

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vsub`

```rust
/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsub_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vsub_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsubq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vsubq_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsub_f32)
#[target_feature(enable = "neon")]
pub fn vsub_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsubq_f32)
#[target_feature(enable = "neon")]
pub fn vsubq_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsub_s16)
#[target_feature(enable = "neon")]
pub fn vsub_s16(a: int16x4_t, b: int16x4_t) -> int16x4_t;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsubq_s16)
#[target_feature(enable = "neon")]
pub fn vsubq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsub_s32)
#[target_feature(enable = "neon")]
pub fn vsub_s32(a: int32x2_t, b: int32x2_t) -> int32x2_t;
```

```rust
/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsubq_s32)
#[target_feature(enable = "neon")]
pub fn vsubq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsub_s64)
#[target_feature(enable = "neon")]
pub fn vsub_s64(a: int64x1_t, b: int64x1_t) -> int64x1_t;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsubq_s64)
#[target_feature(enable = "neon")]
pub fn vsubq_s64(a: int64x2_t, b: int64x2_t) -> int64x2_t;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsub_s8)
#[target_feature(enable = "neon")]
pub fn vsub_s8(a: int8x8_t, b: int8x8_t) -> int8x8_t;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsubq_s8)
#[target_feature(enable = "neon")]
pub fn vsubq_s8(a: int8x16_t, b: int8x16_t) -> int8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L64938).
