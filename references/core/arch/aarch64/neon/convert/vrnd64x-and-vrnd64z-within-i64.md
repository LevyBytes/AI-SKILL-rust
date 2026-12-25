# AArch64 NEON `vrnd64x` and `vrnd64z`: rounding float lanes to 64-bit integers

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrnd64x`

```rust
/// Floating-point round to 64-bit integer, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrnd64x_f32)
// Nightly-only: `stdarch_neon_ftts`
#[target_feature(enable = "neon,frintts")]
pub fn vrnd64x_f32(a: float32x2_t) -> float32x2_t;

/// Floating-point round to 64-bit integer, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrnd64xq_f32)
// Nightly-only: `stdarch_neon_ftts`
#[target_feature(enable = "neon,frintts")]
pub fn vrnd64xq_f32(a: float32x4_t) -> float32x4_t;

/// Floating-point round to 64-bit integer, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrnd64xq_f64)
// Nightly-only: `stdarch_neon_ftts`
#[target_feature(enable = "neon,frintts")]
pub fn vrnd64xq_f64(a: float64x2_t) -> float64x2_t;

/// Floating-point round to 64-bit integer, using current rounding mode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrnd64x_f64)
// Nightly-only: `stdarch_neon_ftts`
#[target_feature(enable = "neon,frintts")]
pub fn vrnd64x_f64(a: float64x1_t) -> float64x1_t;
```

## `vrnd64z`

```rust
/// Floating-point round to 64-bit integer toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrnd64z_f32)
// Nightly-only: `stdarch_neon_ftts`
#[target_feature(enable = "neon,frintts")]
pub fn vrnd64z_f32(a: float32x2_t) -> float32x2_t;

/// Floating-point round to 64-bit integer toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrnd64zq_f32)
// Nightly-only: `stdarch_neon_ftts`
#[target_feature(enable = "neon,frintts")]
pub fn vrnd64zq_f32(a: float32x4_t) -> float32x4_t;

/// Floating-point round to 64-bit integer toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrnd64zq_f64)
// Nightly-only: `stdarch_neon_ftts`
#[target_feature(enable = "neon,frintts")]
pub fn vrnd64zq_f64(a: float64x2_t) -> float64x2_t;

/// Floating-point round to 64-bit integer toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrnd64z_f64)
// Nightly-only: `stdarch_neon_ftts`
#[target_feature(enable = "neon,frintts")]
pub fn vrnd64z_f64(a: float64x1_t) -> float64x1_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L21921).
