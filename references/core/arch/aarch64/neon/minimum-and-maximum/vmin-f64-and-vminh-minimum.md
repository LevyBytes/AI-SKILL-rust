# AArch64 NEON `vmin_f64`, `vminq_f64` and `vminh_f16`: minimum

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmin`

```rust
/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmin_f64)
#[target_feature(enable = "neon")]
pub fn vmin_f64(a: float64x1_t, b: float64x1_t) -> float64x1_t;

/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminq_f64)
#[target_feature(enable = "neon")]
pub fn vminq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;
```

## `vminh`

```rust
/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vminh_f16(a: f16, b: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L12422).
