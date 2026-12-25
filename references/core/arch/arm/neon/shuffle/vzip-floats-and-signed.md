# NEON `vzip` and `vzipq` for floats and signed integers: zipping

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vzip`

```rust
/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzip_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vzip_f16(a: float16x4_t, b: float16x4_t) -> float16x4x2_t;

/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzipq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vzipq_f16(a: float16x8_t, b: float16x8_t) -> float16x8x2_t;

/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzip_f32)
#[target_feature(enable = "neon")]
pub fn vzip_f32(a: float32x2_t, b: float32x2_t) -> float32x2x2_t;

/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzipq_f32)
#[target_feature(enable = "neon")]
pub fn vzipq_f32(a: float32x4_t, b: float32x4_t) -> float32x4x2_t;

/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzip_s32)
#[target_feature(enable = "neon")]
pub fn vzip_s32(a: int32x2_t, b: int32x2_t) -> int32x2x2_t;

/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzip_s8)
#[target_feature(enable = "neon")]
pub fn vzip_s8(a: int8x8_t, b: int8x8_t) -> int8x8x2_t;

/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzip_s16)
#[target_feature(enable = "neon")]
pub fn vzip_s16(a: int16x4_t, b: int16x4_t) -> int16x4x2_t;
```

```rust
/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzipq_s8)
#[target_feature(enable = "neon")]
pub fn vzipq_s8(a: int8x16_t, b: int8x16_t) -> int8x16x2_t;

/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzipq_s16)
#[target_feature(enable = "neon")]
pub fn vzipq_s16(a: int16x8_t, b: int16x8_t) -> int16x8x2_t;

/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzipq_s32)
#[target_feature(enable = "neon")]
pub fn vzipq_s32(a: int32x4_t, b: int32x4_t) -> int32x4x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L69951).
