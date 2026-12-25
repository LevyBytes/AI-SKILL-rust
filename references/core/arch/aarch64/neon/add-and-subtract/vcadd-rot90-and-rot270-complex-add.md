# AArch64 NEON `vcadd_rot90` and `vcadd_rot270`: complex add with rotation

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcadd_rot90`

```rust
/// Floating-point complex add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcadd_rot90_f16)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fp16,fcma")]
pub fn vcadd_rot90_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Floating-point complex add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcaddq_rot90_f16)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fp16,fcma")]
pub fn vcaddq_rot90_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Floating-point complex add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcadd_rot90_f32)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma")]
pub fn vcadd_rot90_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Floating-point complex add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcaddq_rot90_f32)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma")]
pub fn vcaddq_rot90_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;

/// Floating-point complex add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcaddq_rot90_f64)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma")]
pub fn vcaddq_rot90_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;
```

## `vcadd_rot270`

```rust
/// Floating-point complex add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcadd_rot270_f16)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fp16,fcma")]
pub fn vcadd_rot270_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Floating-point complex add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcaddq_rot270_f16)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fp16,fcma")]
pub fn vcaddq_rot270_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Floating-point complex add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcadd_rot270_f32)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma")]
pub fn vcadd_rot270_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Floating-point complex add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcaddq_rot270_f32)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma")]
pub fn vcaddq_rot270_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;

/// Floating-point complex add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcaddq_rot270_f64)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma")]
pub fn vcaddq_rot270_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L1241).
