# AArch64 NEON `vmax_f64`, `vmaxq_f64` and `vmaxh_f16`: maximum

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmax`

```rust
/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmax_f64)
#[target_feature(enable = "neon")]
pub fn vmax_f64(a: float64x1_t, b: float64x1_t) -> float64x1_t;

/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxq_f64)
#[target_feature(enable = "neon")]
pub fn vmaxq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;
```

## `vmaxh`

```rust
/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vmaxh_f16(a: f16, b: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L12052).
