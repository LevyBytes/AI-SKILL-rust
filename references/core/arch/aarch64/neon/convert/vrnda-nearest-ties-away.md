# AArch64 NEON `vrnda`, `vrndaq` and `vrndah_f16`: rounding to the nearest whole float, ties away from zero

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrnda`

```rust
/// Floating-point round to integral, to nearest with ties to away
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrnda_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrnda_f16(a: float16x4_t) -> float16x4_t;

/// Floating-point round to integral, to nearest with ties to away
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndaq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrndaq_f16(a: float16x8_t) -> float16x8_t;

/// Floating-point round to integral, to nearest with ties to away
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrnda_f32)
#[target_feature(enable = "neon")]
pub fn vrnda_f32(a: float32x2_t) -> float32x2_t;

/// Floating-point round to integral, to nearest with ties to away
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndaq_f32)
#[target_feature(enable = "neon")]
pub fn vrndaq_f32(a: float32x4_t) -> float32x4_t;

/// Floating-point round to integral, to nearest with ties to away
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrnda_f64)
#[target_feature(enable = "neon")]
pub fn vrnda_f64(a: float64x1_t) -> float64x1_t;

/// Floating-point round to integral, to nearest with ties to away
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndaq_f64)
#[target_feature(enable = "neon")]
pub fn vrndaq_f64(a: float64x2_t) -> float64x2_t;
```

## `vrndah`

```rust
/// Floating-point round to integral, to nearest with ties to away
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndah_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vrndah_f16(a: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L22106).
