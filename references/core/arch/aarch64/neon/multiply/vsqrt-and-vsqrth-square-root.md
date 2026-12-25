# AArch64 NEON `vsqrt`, `vsqrtq` and `vsqrth_f16`: square root

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vsqrt`

```rust
/// Calculates the square root of each lane.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqrt_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vsqrt_f16(a: float16x4_t) -> float16x4_t;

/// Calculates the square root of each lane.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqrtq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vsqrtq_f16(a: float16x8_t) -> float16x8_t;

/// Calculates the square root of each lane.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqrt_f32)
#[target_feature(enable = "neon")]
pub fn vsqrt_f32(a: float32x2_t) -> float32x2_t;

/// Calculates the square root of each lane.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqrtq_f32)
#[target_feature(enable = "neon")]
pub fn vsqrtq_f32(a: float32x4_t) -> float32x4_t;

/// Calculates the square root of each lane.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqrt_f64)
#[target_feature(enable = "neon")]
pub fn vsqrt_f64(a: float64x1_t) -> float64x1_t;

/// Calculates the square root of each lane.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqrtq_f64)
#[target_feature(enable = "neon")]
pub fn vsqrtq_f64(a: float64x2_t) -> float64x2_t;
```

## `vsqrth`

```rust
/// Floating-point round to integral, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqrth_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vsqrth_f16(a: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L24292).
