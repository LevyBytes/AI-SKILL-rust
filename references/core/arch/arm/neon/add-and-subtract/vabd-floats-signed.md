# NEON `vabd` and `vabdq` for floats and signed integers: absolute difference

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vabd`

```rust
/// Absolute difference between the arguments of Floating
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabd_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vabd_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Absolute difference between the arguments of Floating
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vabdq_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Absolute difference between the arguments of Floating
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabd_f32)
#[target_feature(enable = "neon")]
pub fn vabd_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Absolute difference between the arguments of Floating
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdq_f32)
#[target_feature(enable = "neon")]
pub fn vabdq_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;

/// Absolute difference between the arguments
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabd_s8)
#[target_feature(enable = "neon")]
pub fn vabd_s8(a: int8x8_t, b: int8x8_t) -> int8x8_t;

/// Absolute difference between the arguments
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdq_s8)
#[target_feature(enable = "neon")]
pub fn vabdq_s8(a: int8x16_t, b: int8x16_t) -> int8x16_t;

/// Absolute difference between the arguments
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabd_s16)
#[target_feature(enable = "neon")]
pub fn vabd_s16(a: int16x4_t, b: int16x4_t) -> int16x4_t;
```

```rust
/// Absolute difference between the arguments
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdq_s16)
#[target_feature(enable = "neon")]
pub fn vabdq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;

/// Absolute difference between the arguments
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabd_s32)
#[target_feature(enable = "neon")]
pub fn vabd_s32(a: int32x2_t, b: int32x2_t) -> int32x2_t;

/// Absolute difference between the arguments
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdq_s32)
#[target_feature(enable = "neon")]
pub fn vabdq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L831).
