# NEON `vuzp` and `vuzpq` for floats and signed integers: unzipping

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vuzp`

```rust
/// Unzip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuzp_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vuzp_f16(a: float16x4_t, b: float16x4_t) -> float16x4x2_t;

/// Unzip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuzpq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vuzpq_f16(a: float16x8_t, b: float16x8_t) -> float16x8x2_t;

/// Unzip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuzp_f32)
#[target_feature(enable = "neon")]
pub fn vuzp_f32(a: float32x2_t, b: float32x2_t) -> float32x2x2_t;

/// Unzip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuzpq_f32)
#[target_feature(enable = "neon")]
pub fn vuzpq_f32(a: float32x4_t, b: float32x4_t) -> float32x4x2_t;

/// Unzip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuzp_s32)
#[target_feature(enable = "neon")]
pub fn vuzp_s32(a: int32x2_t, b: int32x2_t) -> int32x2x2_t;

/// Unzip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuzp_s8)
#[target_feature(enable = "neon")]
pub fn vuzp_s8(a: int8x8_t, b: int8x8_t) -> int8x8x2_t;

/// Unzip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuzpq_s8)
#[target_feature(enable = "neon")]
pub fn vuzpq_s8(a: int8x16_t, b: int8x16_t) -> int8x16x2_t;
```

```rust
/// Unzip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuzp_s16)
#[target_feature(enable = "neon")]
pub fn vuzp_s16(a: int16x4_t, b: int16x4_t) -> int16x4x2_t;

/// Unzip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuzpq_s16)
#[target_feature(enable = "neon")]
pub fn vuzpq_s16(a: int16x8_t, b: int16x8_t) -> int16x8x2_t;

/// Unzip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuzpq_s32)
#[target_feature(enable = "neon")]
pub fn vuzpq_s32(a: int32x4_t, b: int32x4_t) -> int32x4x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L68569).
