# AArch64 NEON `vrndm`, `vrndmq` and `vrndmh_f16`: rounding to a whole float, toward minus infinity

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrndm`

```rust
/// Floating-point round to integral, toward minus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndm_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrndm_f16(a: float16x4_t) -> float16x4_t;

/// Floating-point round to integral, toward minus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndmq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrndmq_f16(a: float16x8_t) -> float16x8_t;

/// Floating-point round to integral, toward minus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndm_f32)
#[target_feature(enable = "neon")]
pub fn vrndm_f32(a: float32x2_t) -> float32x2_t;

/// Floating-point round to integral, toward minus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndmq_f32)
#[target_feature(enable = "neon")]
pub fn vrndmq_f32(a: float32x4_t) -> float32x4_t;

/// Floating-point round to integral, toward minus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndm_f64)
#[target_feature(enable = "neon")]
pub fn vrndm_f64(a: float64x1_t) -> float64x1_t;

/// Floating-point round to integral, toward minus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndmq_f64)
#[target_feature(enable = "neon")]
pub fn vrndmq_f64(a: float64x2_t) -> float64x2_t;
```

## `vrndmh`

```rust
/// Floating-point round to integral, toward minus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndmh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vrndmh_f16(a: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L22297).
