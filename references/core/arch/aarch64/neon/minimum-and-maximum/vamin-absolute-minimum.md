# AArch64 NEON `vamin` and `vaminq`: smaller absolute value

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vamin`

```rust
/// Multi-vector floating-point absolute minimum
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vamin_f16)
// Nightly-only: `faminmax`
#[target_feature(enable = "neon,faminmax")]
pub fn vamin_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Multi-vector floating-point absolute minimum
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaminq_f16)
// Nightly-only: `faminmax`
#[target_feature(enable = "neon,faminmax")]
pub fn vaminq_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Multi-vector floating-point absolute minimum
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vamin_f32)
// Nightly-only: `faminmax`
#[target_feature(enable = "neon,faminmax")]
pub fn vamin_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Multi-vector floating-point absolute minimum
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaminq_f32)
// Nightly-only: `faminmax`
#[target_feature(enable = "neon,faminmax")]
pub fn vaminq_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;

/// Multi-vector floating-point absolute minimum
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaminq_f64)
// Nightly-only: `faminmax`
#[target_feature(enable = "neon,faminmax")]
pub fn vaminq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L827).
