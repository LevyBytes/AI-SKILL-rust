# NEON `vcge` and `vcgeq` for floats and signed integers: greater than or equal

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcge`

```rust
/// Floating-point compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcge_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcge_f16(a: float16x4_t, b: float16x4_t) -> uint16x4_t;

/// Floating-point compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgeq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcgeq_f16(a: float16x8_t, b: float16x8_t) -> uint16x8_t;

/// Floating-point compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcge_f32)
#[target_feature(enable = "neon")]
pub fn vcge_f32(a: float32x2_t, b: float32x2_t) -> uint32x2_t;

/// Floating-point compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgeq_f32)
#[target_feature(enable = "neon")]
pub fn vcgeq_f32(a: float32x4_t, b: float32x4_t) -> uint32x4_t;

/// Compare signed greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcge_s8)
#[target_feature(enable = "neon")]
pub fn vcge_s8(a: int8x8_t, b: int8x8_t) -> uint8x8_t;

/// Compare signed greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgeq_s8)
#[target_feature(enable = "neon")]
pub fn vcgeq_s8(a: int8x16_t, b: int8x16_t) -> uint8x16_t;

/// Compare signed greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcge_s16)
#[target_feature(enable = "neon")]
pub fn vcge_s16(a: int16x4_t, b: int16x4_t) -> uint16x4_t;
```

```rust
/// Compare signed greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgeq_s16)
#[target_feature(enable = "neon")]
pub fn vcgeq_s16(a: int16x8_t, b: int16x8_t) -> uint16x8_t;

/// Compare signed greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcge_s32)
#[target_feature(enable = "neon")]
pub fn vcge_s32(a: int32x2_t, b: int32x2_t) -> uint32x2_t;

/// Compare signed greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgeq_s32)
#[target_feature(enable = "neon")]
pub fn vcgeq_s32(a: int32x4_t, b: int32x4_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L5565).
