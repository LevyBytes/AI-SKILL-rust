# AArch64 NEON `vpmaxnm`, `vpmaxnmq`, `vpmaxnmqd_f64` and `vpmaxnms_f32`: maximum number of neighbouring lanes

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vpmaxnm`

```rust
/// Floating-point add pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmaxnm_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vpmaxnm_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Floating-point add pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmaxnmq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vpmaxnmq_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Floating-point Maximum Number Pairwise (vector).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmaxnm_f32)
#[target_feature(enable = "neon")]
pub fn vpmaxnm_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Floating-point Maximum Number Pairwise (vector).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmaxnmq_f32)
#[target_feature(enable = "neon")]
pub fn vpmaxnmq_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;

/// Floating-point Maximum Number Pairwise (vector).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmaxnmq_f64)
#[target_feature(enable = "neon")]
pub fn vpmaxnmq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;
```

## `vpmaxnmqd`

```rust
/// Floating-point maximum number pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmaxnmqd_f64)
#[target_feature(enable = "neon")]
pub fn vpmaxnmqd_f64(a: float64x2_t) -> f64;
```

## `vpmaxnms`

```rust
/// Floating-point maximum number pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmaxnms_f32)
#[target_feature(enable = "neon")]
pub fn vpmaxnms_f32(a: float32x2_t) -> f32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L14689).
