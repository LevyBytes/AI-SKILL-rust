# NEON `vext` and `vextq` for floats and signed integers: extracting from a pair of vectors

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vext`

```rust
/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vext_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vext_f16(a: float16x4_t, b: float16x4_t, const N: i32) -> float16x4_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vext_f32)
#[target_feature(enable = "neon")]
pub fn vext_f32(a: float32x2_t, b: float32x2_t, const N: i32) -> float32x2_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vextq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vextq_f16(a: float16x8_t, b: float16x8_t, const N: i32) -> float16x8_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vextq_f32)
#[target_feature(enable = "neon")]
pub fn vextq_f32(a: float32x4_t, b: float32x4_t, const N: i32) -> float32x4_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vext_s32)
#[target_feature(enable = "neon")]
pub fn vext_s32(a: int32x2_t, b: int32x2_t, const N: i32) -> int32x2_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vext_s64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vext_s64(a: int64x1_t, _b: int64x1_t, const N: i32) -> int64x1_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vext_s8)
#[target_feature(enable = "neon")]
pub fn vext_s8(a: int8x8_t, b: int8x8_t, const N: i32) -> int8x8_t;
```

```rust
/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vextq_s16)
#[target_feature(enable = "neon")]
pub fn vextq_s16(a: int16x8_t, b: int16x8_t, const N: i32) -> int16x8_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vext_s16)
#[target_feature(enable = "neon")]
pub fn vext_s16(a: int16x4_t, b: int16x4_t, const N: i32) -> int16x4_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vextq_s32)
#[target_feature(enable = "neon")]
pub fn vextq_s32(a: int32x4_t, b: int32x4_t, const N: i32) -> int32x4_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vextq_s64)
#[target_feature(enable = "neon")]
pub fn vextq_s64(a: int64x2_t, b: int64x2_t, const N: i32) -> int64x2_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vextq_s8)
#[target_feature(enable = "neon")]
pub fn vextq_s8(a: int8x16_t, b: int8x16_t, const N: i32) -> int8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L13372).
