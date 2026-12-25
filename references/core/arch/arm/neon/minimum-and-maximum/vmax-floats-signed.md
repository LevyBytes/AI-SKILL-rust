# NEON `vmax` and `vmaxq` for floats and signed integers: maximum

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmax`

```rust
/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmax_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vmax_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vmaxq_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmax_f32)
#[target_feature(enable = "neon")]
pub fn vmax_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxq_f32)
#[target_feature(enable = "neon")]
pub fn vmaxq_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;

/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmax_s8)
#[target_feature(enable = "neon")]
pub fn vmax_s8(a: int8x8_t, b: int8x8_t) -> int8x8_t;

/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxq_s8)
#[target_feature(enable = "neon")]
pub fn vmaxq_s8(a: int8x16_t, b: int8x16_t) -> int8x16_t;

/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmax_s16)
#[target_feature(enable = "neon")]
pub fn vmax_s16(a: int16x4_t, b: int16x4_t) -> int16x4_t;
```

```rust
/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxq_s16)
#[target_feature(enable = "neon")]
pub fn vmaxq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;

/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmax_s32)
#[target_feature(enable = "neon")]
pub fn vmax_s32(a: int32x2_t, b: int32x2_t) -> int32x2_t;

/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxq_s32)
#[target_feature(enable = "neon")]
pub fn vmaxq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L27697).
