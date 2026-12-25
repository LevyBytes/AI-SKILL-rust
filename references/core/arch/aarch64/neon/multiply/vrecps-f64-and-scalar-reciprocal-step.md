# AArch64 NEON `vrecps_f64`, `vrecpsq_f64`, `vrecpsd`, `vrecpss` and `vrecpsh`: reciprocal step

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrecps`

```rust
/// Floating-point reciprocal step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecps_f64)
#[target_feature(enable = "neon")]
pub fn vrecps_f64(a: float64x1_t, b: float64x1_t) -> float64x1_t;

/// Floating-point reciprocal step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpsq_f64)
#[target_feature(enable = "neon")]
pub fn vrecpsq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;
```

## `vrecpsd`

```rust
/// Floating-point reciprocal step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpsd_f64)
#[target_feature(enable = "neon")]
pub fn vrecpsd_f64(a: f64, b: f64) -> f64;
```

## `vrecpss`

```rust
/// Floating-point reciprocal step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpss_f32)
#[target_feature(enable = "neon")]
pub fn vrecpss_f32(a: f32, b: f32) -> f32;
```

## `vrecpsh`

```rust
/// Floating-point reciprocal step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpsh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vrecpsh_f16(a: f16, b: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L21065).
