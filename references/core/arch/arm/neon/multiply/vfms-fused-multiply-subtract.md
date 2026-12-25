# NEON `vfms`, `vfmsq` and `vfms_n_f32`: fused multiply-subtract

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vfms`

```rust
/// Floating-point fused multiply-subtract from accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfms_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vfms_f16(a: float16x4_t, b: float16x4_t, c: float16x4_t) -> float16x4_t;

/// Floating-point fused multiply-subtract from accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmsq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vfmsq_f16(a: float16x8_t, b: float16x8_t, c: float16x8_t) -> float16x8_t;

/// Floating-point fused multiply-subtract from accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfms_f32)
#[target_feature(enable = "neon")]
pub fn vfms_f32(a: float32x2_t, b: float32x2_t, c: float32x2_t) -> float32x2_t;

/// Floating-point fused multiply-subtract from accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmsq_f32)
#[target_feature(enable = "neon")]
pub fn vfmsq_f32(a: float32x4_t, b: float32x4_t, c: float32x4_t) -> float32x4_t;

/// Floating-point fused Multiply-subtract to accumulator(vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfms_n_f32)
#[target_feature(enable = "neon")]
pub fn vfms_n_f32(a: float32x2_t, b: float32x2_t, c: f32) -> float32x2_t;

/// Floating-point fused Multiply-subtract to accumulator(vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmsq_n_f32)
#[target_feature(enable = "neon")]
pub fn vfmsq_n_f32(a: float32x4_t, b: float32x4_t, c: f32) -> float32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L15072).
