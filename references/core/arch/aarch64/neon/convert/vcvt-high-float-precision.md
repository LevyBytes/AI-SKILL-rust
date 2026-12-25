# AArch64 NEON `vcvt_high_f16_f32`, `vcvt_high_f32_f16`, `vcvt_high_f32_f64` and `vcvt_high_f64_f32`: float width and the upper half

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcvt_high`

```rust
/// Floating-point convert to lower precision
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_high_f16_f32)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vcvt_high_f16_f32(a: float16x4_t, b: float32x4_t) -> float16x8_t;

/// Floating-point convert to higher precision
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_high_f32_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vcvt_high_f32_f16(a: float16x8_t) -> float32x4_t;

/// Floating-point convert to lower precision narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_high_f32_f64)
#[target_feature(enable = "neon")]
pub fn vcvt_high_f32_f64(a: float32x2_t, b: float64x2_t) -> float32x4_t;

/// Floating-point convert to higher precision long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_high_f64_f32)
#[target_feature(enable = "neon")]
pub fn vcvt_high_f64_f32(a: float32x4_t) -> float64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L5628).
