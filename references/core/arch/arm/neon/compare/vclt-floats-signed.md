# NEON `vclt` and `vcltq` for floats and signed integers: less than

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vclt`

```rust
/// Floating-point compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclt_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vclt_f16(a: float16x4_t, b: float16x4_t) -> uint16x4_t;

/// Floating-point compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcltq_f16(a: float16x8_t, b: float16x8_t) -> uint16x8_t;

/// Floating-point compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclt_f32)
#[target_feature(enable = "neon")]
pub fn vclt_f32(a: float32x2_t, b: float32x2_t) -> uint32x2_t;

/// Floating-point compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltq_f32)
#[target_feature(enable = "neon")]
pub fn vcltq_f32(a: float32x4_t, b: float32x4_t) -> uint32x4_t;

/// Compare signed less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclt_s8)
#[target_feature(enable = "neon")]
pub fn vclt_s8(a: int8x8_t, b: int8x8_t) -> uint8x8_t;

/// Compare signed less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltq_s8)
#[target_feature(enable = "neon")]
pub fn vcltq_s8(a: int8x16_t, b: int8x16_t) -> uint8x16_t;

/// Compare signed less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclt_s16)
#[target_feature(enable = "neon")]
pub fn vclt_s16(a: int16x4_t, b: int16x4_t) -> uint16x4_t;
```

```rust
/// Compare signed less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltq_s16)
#[target_feature(enable = "neon")]
pub fn vcltq_s16(a: int16x8_t, b: int16x8_t) -> uint16x8_t;

/// Compare signed less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclt_s32)
#[target_feature(enable = "neon")]
pub fn vclt_s32(a: int32x2_t, b: int32x2_t) -> uint32x2_t;

/// Compare signed less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltq_s32)
#[target_feature(enable = "neon")]
pub fn vcltq_s32(a: int32x4_t, b: int32x4_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L7017).
