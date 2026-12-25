# NEON `vrsqrte` and `vrsqrts`: reciprocal square root estimate and refinement step

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrsqrte`

```rust
/// Reciprocal square-root estimate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrte_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrsqrte_f16(a: float16x4_t) -> float16x4_t;

/// Reciprocal square-root estimate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrteq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrsqrteq_f16(a: float16x8_t) -> float16x8_t;

/// Reciprocal square-root estimate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrte_f32)
#[target_feature(enable = "neon")]
pub fn vrsqrte_f32(a: float32x2_t) -> float32x2_t;

/// Reciprocal square-root estimate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrteq_f32)
#[target_feature(enable = "neon")]
pub fn vrsqrteq_f32(a: float32x4_t) -> float32x4_t;

/// Unsigned reciprocal square root estimate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrte_u32)
#[target_feature(enable = "neon")]
pub fn vrsqrte_u32(a: uint32x2_t) -> uint32x2_t;

/// Unsigned reciprocal square root estimate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrteq_u32)
#[target_feature(enable = "neon")]
pub fn vrsqrteq_u32(a: uint32x4_t) -> uint32x4_t;
```

## `vrsqrts`

```rust
/// Floating-point reciprocal square root step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrts_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrsqrts_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Floating-point reciprocal square root step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrtsq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrsqrtsq_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Floating-point reciprocal square root step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrts_f32)
#[target_feature(enable = "neon")]
pub fn vrsqrts_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Floating-point reciprocal square root step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrtsq_f32)
#[target_feature(enable = "neon")]
pub fn vrsqrtsq_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L52531).
