# AArch64 NEON `vrsqrte_f64`, `vrsqrteq_f64`, `vrsqrted`, `vrsqrtes` and `vrsqrteh`: reciprocal square root estimate

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrsqrte`

```rust
/// Reciprocal square-root estimate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrte_f64)
#[target_feature(enable = "neon")]
pub fn vrsqrte_f64(a: float64x1_t) -> float64x1_t;

/// Reciprocal square-root estimate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrteq_f64)
#[target_feature(enable = "neon")]
pub fn vrsqrteq_f64(a: float64x2_t) -> float64x2_t;
```

## `vrsqrted`

```rust
/// Reciprocal square-root estimate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrted_f64)
#[target_feature(enable = "neon")]
pub fn vrsqrted_f64(a: f64) -> f64;
```

## `vrsqrtes`

```rust
/// Reciprocal square-root estimate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrtes_f32)
#[target_feature(enable = "neon")]
pub fn vrsqrtes_f32(a: f32) -> f32;
```

## `vrsqrteh`

```rust
/// Reciprocal square-root estimate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsqrteh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vrsqrteh_f16(a: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L22679).
