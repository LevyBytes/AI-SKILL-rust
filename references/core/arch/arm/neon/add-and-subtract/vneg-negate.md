# NEON `vneg` and `vnegq`: negation

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vneg`

```rust
/// Negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vneg_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vneg_f16(a: float16x4_t) -> float16x4_t;

/// Negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vnegq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vnegq_f16(a: float16x8_t) -> float16x8_t;

/// Negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vneg_f32)
#[target_feature(enable = "neon")]
pub fn vneg_f32(a: float32x2_t) -> float32x2_t;

/// Negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vnegq_f32)
#[target_feature(enable = "neon")]
pub fn vnegq_f32(a: float32x4_t) -> float32x4_t;

/// Negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vneg_s8)
#[target_feature(enable = "neon")]
pub fn vneg_s8(a: int8x8_t) -> int8x8_t;

/// Negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vnegq_s8)
#[target_feature(enable = "neon")]
pub fn vnegq_s8(a: int8x16_t) -> int8x16_t;

/// Negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vneg_s16)
#[target_feature(enable = "neon")]
pub fn vneg_s16(a: int16x4_t) -> int16x4_t;
```

```rust
/// Negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vnegq_s16)
#[target_feature(enable = "neon")]
pub fn vnegq_s16(a: int16x8_t) -> int16x8_t;

/// Negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vneg_s32)
#[target_feature(enable = "neon")]
pub fn vneg_s32(a: int32x2_t) -> int32x2_t;

/// Negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vnegq_s32)
#[target_feature(enable = "neon")]
pub fn vnegq_s32(a: int32x4_t) -> int32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L34172).
