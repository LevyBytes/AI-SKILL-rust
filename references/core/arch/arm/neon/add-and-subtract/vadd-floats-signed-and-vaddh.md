# NEON `vadd` and `vaddq` for floats and signed integers, and `vaddh_f16`: add

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vadd`

```rust
/// Floating-point Add (vector).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vadd_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vadd_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Floating-point Add (vector).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vaddq_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Vector add.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vadd_f32)
#[target_feature(enable = "neon")]
pub fn vadd_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Vector add.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddq_f32)
#[target_feature(enable = "neon")]
pub fn vaddq_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;

/// Vector add.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vadd_s16)
#[target_feature(enable = "neon")]
pub fn vadd_s16(a: int16x4_t, b: int16x4_t) -> int16x4_t;

/// Vector add.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vadd_s32)
#[target_feature(enable = "neon")]
pub fn vadd_s32(a: int32x2_t, b: int32x2_t) -> int32x2_t;

/// Vector add.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vadd_s8)
#[target_feature(enable = "neon")]
pub fn vadd_s8(a: int8x8_t, b: int8x8_t) -> int8x8_t;
```

```rust
/// Vector add.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddq_s16)
#[target_feature(enable = "neon")]
pub fn vaddq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;

/// Vector add.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddq_s32)
#[target_feature(enable = "neon")]
pub fn vaddq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;

/// Vector add.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddq_s64)
#[target_feature(enable = "neon")]
pub fn vaddq_s64(a: int64x2_t, b: int64x2_t) -> int64x2_t;

/// Vector add.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddq_s8)
#[target_feature(enable = "neon")]
pub fn vaddq_s8(a: int8x16_t, b: int8x16_t) -> int8x16_t;
```

## `vaddh`

```rust
/// Add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vaddh_f16(a: f16, b: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L1683).
