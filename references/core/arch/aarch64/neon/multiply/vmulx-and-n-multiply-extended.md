# AArch64 NEON `vmulx`, `vmulxq` and `vmulx_n_f16`: multiply extended

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmulx`

```rust
/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulx_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vmulx_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vmulxq_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulx_f32)
#[target_feature(enable = "neon")]
pub fn vmulx_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxq_f32)
#[target_feature(enable = "neon")]
pub fn vmulxq_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulx_f64)
#[target_feature(enable = "neon")]
pub fn vmulx_f64(a: float64x1_t, b: float64x1_t) -> float64x1_t;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxq_f64)
#[target_feature(enable = "neon")]
pub fn vmulxq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;

/// Vector multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulx_n_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vmulx_n_f16(a: float16x4_t, b: f16) -> float16x4_t;
```

```rust
/// Vector multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxq_n_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vmulxq_n_f16(a: float16x8_t, b: f16) -> float16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L13785).
