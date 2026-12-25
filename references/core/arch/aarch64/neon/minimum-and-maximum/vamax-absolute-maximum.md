# AArch64 NEON `vamax` and `vamaxq`: larger absolute value

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vamax`

```rust
/// Multi-vector floating-point absolute maximum
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vamax_f16)
// Nightly-only: `faminmax`
#[target_feature(enable = "neon,faminmax")]
pub fn vamax_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Multi-vector floating-point absolute maximum
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vamaxq_f16)
// Nightly-only: `faminmax`
#[target_feature(enable = "neon,faminmax")]
pub fn vamaxq_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Multi-vector floating-point absolute maximum
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vamax_f32)
// Nightly-only: `faminmax`
#[target_feature(enable = "neon,faminmax")]
pub fn vamax_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Multi-vector floating-point absolute maximum
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vamaxq_f32)
// Nightly-only: `faminmax`
#[target_feature(enable = "neon,faminmax")]
pub fn vamaxq_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;

/// Multi-vector floating-point absolute maximum
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vamaxq_f64)
// Nightly-only: `faminmax`
#[target_feature(enable = "neon,faminmax")]
pub fn vamaxq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L747).
