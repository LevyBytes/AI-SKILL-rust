# AArch64 NEON `vrndp`, `vrndpq` and `vrndph_f16`: rounding to a whole float, toward plus infinity

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrndp`

```rust
/// Floating-point round to integral, toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndp_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrndp_f16(a: float16x4_t) -> float16x4_t;

/// Floating-point round to integral, toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndpq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrndpq_f16(a: float16x8_t) -> float16x8_t;

/// Floating-point round to integral, toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndp_f32)
#[target_feature(enable = "neon")]
pub fn vrndp_f32(a: float32x2_t) -> float32x2_t;

/// Floating-point round to integral, toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndpq_f32)
#[target_feature(enable = "neon")]
pub fn vrndpq_f32(a: float32x4_t) -> float32x4_t;

/// Floating-point round to integral, toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndp_f64)
#[target_feature(enable = "neon")]
pub fn vrndp_f64(a: float64x1_t) -> float64x1_t;

/// Floating-point round to integral, toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndpq_f64)
#[target_feature(enable = "neon")]
pub fn vrndpq_f64(a: float64x2_t) -> float64x2_t;
```

## `vrndph`

```rust
/// Floating-point round to integral, toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndph_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vrndph_f16(a: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L22428).
