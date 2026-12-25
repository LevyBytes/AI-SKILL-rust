# AArch64 NEON `vpminnm`, `vpminnmq`, `vpminnmqd_f64` and `vpminnms_f32`: minimum number of neighbouring lanes

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vpminnm`

```rust
/// Floating-point add pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpminnm_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vpminnm_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Floating-point add pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpminnmq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vpminnmq_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Floating-point Minimum Number Pairwise (vector).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpminnm_f32)
#[target_feature(enable = "neon")]
pub fn vpminnm_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Floating-point Minimum Number Pairwise (vector).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpminnmq_f32)
#[target_feature(enable = "neon")]
pub fn vpminnmq_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;

/// Floating-point Minimum Number Pairwise (vector).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpminnmq_f64)
#[target_feature(enable = "neon")]
pub fn vpminnmq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;
```

## `vpminnmqd`

```rust
/// Floating-point minimum number pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpminnmqd_f64)
#[target_feature(enable = "neon")]
pub fn vpminnmqd_f64(a: float64x2_t) -> f64;
```

## `vpminnms`

```rust
/// Floating-point minimum number pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpminnms_f32)
#[target_feature(enable = "neon")]
pub fn vpminnms_f32(a: float32x2_t) -> f32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L15400).
