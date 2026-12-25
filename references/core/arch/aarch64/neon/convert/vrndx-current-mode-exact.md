# AArch64 NEON `vrndx`, `vrndxq` and `vrndxh_f16`: exact rounding to a whole float in the current mode

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrndx`

```rust
/// Floating-point round to integral exact, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndx_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrndx_f16(a: float16x4_t) -> float16x4_t;

/// Floating-point round to integral exact, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndxq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrndxq_f16(a: float16x8_t) -> float16x8_t;

/// Floating-point round to integral exact, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndx_f32)
#[target_feature(enable = "neon")]
pub fn vrndx_f32(a: float32x2_t) -> float32x2_t;

/// Floating-point round to integral exact, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndxq_f32)
#[target_feature(enable = "neon")]
pub fn vrndxq_f32(a: float32x4_t) -> float32x4_t;

/// Floating-point round to integral exact, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndx_f64)
#[target_feature(enable = "neon")]
pub fn vrndx_f64(a: float64x1_t) -> float64x1_t;

/// Floating-point round to integral exact, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndxq_f64)
#[target_feature(enable = "neon")]
pub fn vrndxq_f64(a: float64x2_t) -> float64x2_t;
```

## `vrndxh`

```rust
/// Floating-point round to integral, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndxh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vrndxh_f16(a: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L22494).
