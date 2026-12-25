# NEON `vcgt` and `vcgtq` for floats and signed integers: greater than

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcgt`

```rust
/// Floating-point compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgt_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcgt_f16(a: float16x4_t, b: float16x4_t) -> uint16x4_t;

/// Floating-point compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcgtq_f16(a: float16x8_t, b: float16x8_t) -> uint16x8_t;

/// Floating-point compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgt_f32)
#[target_feature(enable = "neon")]
pub fn vcgt_f32(a: float32x2_t, b: float32x2_t) -> uint32x2_t;

/// Floating-point compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtq_f32)
#[target_feature(enable = "neon")]
pub fn vcgtq_f32(a: float32x4_t, b: float32x4_t) -> uint32x4_t;

/// Compare signed greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgt_s8)
#[target_feature(enable = "neon")]
pub fn vcgt_s8(a: int8x8_t, b: int8x8_t) -> uint8x8_t;

/// Compare signed greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtq_s8)
#[target_feature(enable = "neon")]
pub fn vcgtq_s8(a: int8x16_t, b: int8x16_t) -> uint8x16_t;

/// Compare signed greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgt_s16)
#[target_feature(enable = "neon")]
pub fn vcgt_s16(a: int16x4_t, b: int16x4_t) -> uint16x4_t;
```

```rust
/// Compare signed greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtq_s16)
#[target_feature(enable = "neon")]
pub fn vcgtq_s16(a: int16x8_t, b: int16x8_t) -> uint16x8_t;

/// Compare signed greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgt_s32)
#[target_feature(enable = "neon")]
pub fn vcgt_s32(a: int32x2_t, b: int32x2_t) -> uint32x2_t;

/// Compare signed greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtq_s32)
#[target_feature(enable = "neon")]
pub fn vcgtq_s32(a: int32x4_t, b: int32x4_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L5949).
