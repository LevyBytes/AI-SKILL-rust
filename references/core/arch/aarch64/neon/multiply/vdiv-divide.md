# AArch64 NEON `vdiv`, `vdivq` and `vdivh_f16`: division

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vdiv`

```rust
/// Divide
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdiv_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vdiv_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Divide
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdivq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vdivq_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Divide
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdiv_f32)
#[target_feature(enable = "neon")]
pub fn vdiv_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Divide
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdivq_f32)
#[target_feature(enable = "neon")]
pub fn vdivq_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;

/// Divide
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdiv_f64)
#[target_feature(enable = "neon")]
pub fn vdiv_f64(a: float64x1_t, b: float64x1_t) -> float64x1_t;

/// Divide
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdivq_f64)
#[target_feature(enable = "neon")]
pub fn vdivq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;
```

## `vdivh`

```rust
/// Divide
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdivh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vdivh_f16(a: f16, b: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L7892).
