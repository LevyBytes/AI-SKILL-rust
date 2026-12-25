# NEON `vrecpe` and `vrecps`: reciprocal estimate and refinement step

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrecpe`

```rust
/// Reciprocal estimate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpe_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrecpe_f16(a: float16x4_t) -> float16x4_t;

/// Reciprocal estimate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpeq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrecpeq_f16(a: float16x8_t) -> float16x8_t;

/// Reciprocal estimate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpe_f32)
#[target_feature(enable = "neon")]
pub fn vrecpe_f32(a: float32x2_t) -> float32x2_t;

/// Reciprocal estimate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpeq_f32)
#[target_feature(enable = "neon")]
pub fn vrecpeq_f32(a: float32x4_t) -> float32x4_t;

/// Unsigned reciprocal estimate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpe_u32)
#[target_feature(enable = "neon")]
pub fn vrecpe_u32(a: uint32x2_t) -> uint32x2_t;

/// Unsigned reciprocal estimate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpeq_u32)
#[target_feature(enable = "neon")]
pub fn vrecpeq_u32(a: uint32x4_t) -> uint32x4_t;
```

## `vrecps`

```rust
/// Floating-point reciprocal step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecps_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrecps_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Floating-point reciprocal step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpsq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrecpsq_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Floating-point reciprocal step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecps_f32)
#[target_feature(enable = "neon")]
pub fn vrecps_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Floating-point reciprocal step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpsq_f32)
#[target_feature(enable = "neon")]
pub fn vrecpsq_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L41991).
