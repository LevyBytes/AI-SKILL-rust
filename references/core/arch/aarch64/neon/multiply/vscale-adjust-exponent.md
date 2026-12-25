# AArch64 NEON `vscale` and `vscaleq`: adjusting float exponents

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vscale`

```rust
/// Multi-vector floating-point adjust exponent
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vscale_f16)
// Nightly-only: `stdarch_neon_fp8`
#[target_feature(enable = "neon,fp8")]
pub fn vscale_f16(vn: float16x4_t, vm: int16x4_t) -> float16x4_t;

/// Multi-vector floating-point adjust exponent
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vscaleq_f16)
// Nightly-only: `stdarch_neon_fp8`
#[target_feature(enable = "neon,fp8")]
pub fn vscaleq_f16(vn: float16x8_t, vm: int16x8_t) -> float16x8_t;

/// Multi-vector floating-point adjust exponent
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vscale_f32)
// Nightly-only: `stdarch_neon_fp8`
#[target_feature(enable = "neon,fp8")]
pub fn vscale_f32(vn: float32x2_t, vm: int32x2_t) -> float32x2_t;

/// Multi-vector floating-point adjust exponent
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vscaleq_f32)
// Nightly-only: `stdarch_neon_fp8`
#[target_feature(enable = "neon,fp8")]
pub fn vscaleq_f32(vn: float32x4_t, vm: int32x4_t) -> float32x4_t;

/// Multi-vector floating-point adjust exponent
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vscaleq_f64)
// Nightly-only: `stdarch_neon_fp8`
#[target_feature(enable = "neon,fp8")]
pub fn vscaleq_f64(vn: float64x2_t, vm: int64x2_t) -> float64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L22985).
