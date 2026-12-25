# AArch64 NEON `vrsqrts_f64`, `vrsqrtsq_f64`, `vrsqrtsd`, `vrsqrtss` and `vrsqrtsh`: reciprocal square root step

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrsqrts`

```rust
/// Floating-point reciprocal square root step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrts_f64)
#[target_feature(enable = "neon")]
pub fn vrsqrts_f64(a: float64x1_t, b: float64x1_t) -> float64x1_t;

/// Floating-point reciprocal square root step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrtsq_f64)
#[target_feature(enable = "neon")]
pub fn vrsqrtsq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;
```

## `vrsqrtsd`

```rust
/// Floating-point reciprocal square root step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrtsd_f64)
#[target_feature(enable = "neon")]
pub fn vrsqrtsd_f64(a: f64, b: f64) -> f64;
```

## `vrsqrtss`

```rust
/// Floating-point reciprocal square root step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrtss_f32)
#[target_feature(enable = "neon")]
pub fn vrsqrtss_f32(a: f32, b: f32) -> f32;
```

## `vrsqrtsh`

```rust
/// Floating-point reciprocal square root step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrtsh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vrsqrtsh_f16(a: f16, b: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L22760).
