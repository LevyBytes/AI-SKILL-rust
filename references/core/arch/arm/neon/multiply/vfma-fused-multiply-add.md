# NEON `vfma`, `vfmaq` and `vfma_n_f32`: fused multiply-add

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vfma`

```rust
/// Floating-point fused Multiply-Add to accumulator (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfma_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vfma_f16(a: float16x4_t, b: float16x4_t, c: float16x4_t) -> float16x4_t;

/// Floating-point fused Multiply-Add to accumulator (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmaq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vfmaq_f16(a: float16x8_t, b: float16x8_t, c: float16x8_t) -> float16x8_t;

/// Floating-point fused Multiply-Add to accumulator(vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfma_f32)
#[target_feature(enable = "neon")]
pub fn vfma_f32(a: float32x2_t, b: float32x2_t, c: float32x2_t) -> float32x2_t;

/// Floating-point fused Multiply-Add to accumulator(vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmaq_f32)
#[target_feature(enable = "neon")]
pub fn vfmaq_f32(a: float32x4_t, b: float32x4_t, c: float32x4_t) -> float32x4_t;

/// Floating-point fused Multiply-Add to accumulator(vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfma_n_f32)
#[target_feature(enable = "neon")]
pub fn vfma_n_f32(a: float32x2_t, b: float32x2_t, c: f32) -> float32x2_t;

/// Floating-point fused Multiply-Add to accumulator(vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmaq_n_f32)
#[target_feature(enable = "neon")]
pub fn vfmaq_n_f32(a: float32x4_t, b: float32x4_t, c: f32) -> float32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L14943).
