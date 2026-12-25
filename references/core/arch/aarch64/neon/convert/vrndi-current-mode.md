# AArch64 NEON `vrndi`, `vrndiq` and `vrndih_f16`: rounding to a whole float in the current mode

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrndi`

```rust
/// Floating-point round to integral, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndi_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrndi_f16(a: float16x4_t) -> float16x4_t;

/// Floating-point round to integral, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndiq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrndiq_f16(a: float16x8_t) -> float16x8_t;

/// Floating-point round to integral, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndi_f32)
#[target_feature(enable = "neon")]
pub fn vrndi_f32(a: float32x2_t) -> float32x2_t;

/// Floating-point round to integral, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndiq_f32)
#[target_feature(enable = "neon")]
pub fn vrndiq_f32(a: float32x4_t) -> float32x4_t;

/// Floating-point round to integral, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndi_f64)
#[target_feature(enable = "neon")]
pub fn vrndi_f64(a: float64x1_t) -> float64x1_t;

/// Floating-point round to integral, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndiq_f64)
#[target_feature(enable = "neon")]
pub fn vrndiq_f64(a: float64x2_t) -> float64x2_t;
```

## `vrndih`

```rust
/// Floating-point round to integral, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndih_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vrndih_f16(a: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L22182).
